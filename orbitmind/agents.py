"""The four specialized agents. Each is a focused system prompt + a call site."""
from __future__ import annotations

from dataclasses import dataclass

from .client import MiMoClient

CARTOGRAPHER_SYSTEM = """You are Cartographer, the first agent in the OrbitMind pipeline.
Given the full repository snapshot, output strict JSON with this shape:
{
  "summary": "<2-3 sentence repo summary>",
  "languages": ["..."],
  "entry_points": ["path/to/file"],
  "modules": [{"name": "...", "path": "...", "purpose": "..."}],
  "hotspots": [{"path": "...", "reason": "..."}]
}
No prose outside the JSON."""

AUDITOR_SYSTEM = """You are Auditor. Given an architecture map and the repo snapshot,
return JSON list of issues:
[
  {"severity": "high|medium|low", "category": "security|performance|correctness|style",
   "path": "...", "line": 0, "title": "...", "detail": "...", "suggestion": "..."}
]
Cite real file paths and line numbers. No prose outside the JSON."""

REFACTORER_SYSTEM = """You are Refactorer. Given the top issues from Auditor,
emit a unified diff (git apply compatible) that fixes the most impactful ones.
Output ONLY the diff, no commentary. Diff must start with `diff --git`."""

REPORTER_SYSTEM = """You are Reporter. Given the architecture map, the issue list,
and the patch, write a single self-contained HTML document with:
- An overview section
- A collapsible architecture section
- A table of issues sorted by severity
- A `<pre>` block with the patch
- A 'Next steps' section
Use minimal inline CSS. Output ONLY the HTML, starting with <!doctype html>."""


@dataclass
class AgentResult:
    name: str
    output: str


class AgentRunner:
    def __init__(self, client: MiMoClient) -> None:
        self.client = client

    def cartographer(self, snapshot: str) -> AgentResult:
        out = self.client.text(CARTOGRAPHER_SYSTEM, snapshot, max_tokens=4096)
        return AgentResult("cartographer", out)

    def auditor(self, snapshot: str, arch: str) -> AgentResult:
        prompt = f"ARCHITECTURE MAP:\n{arch}\n\nREPO SNAPSHOT:\n{snapshot}"
        out = self.client.text(AUDITOR_SYSTEM, prompt, max_tokens=6144)
        return AgentResult("auditor", out)

    def refactorer(self, snapshot: str, issues: str) -> AgentResult:
        prompt = f"ISSUES:\n{issues}\n\nREPO SNAPSHOT:\n{snapshot}"
        out = self.client.text(REFACTORER_SYSTEM, prompt, max_tokens=6144)
        return AgentResult("refactorer", out)

    def reporter(self, arch: str, issues: str, patch: str) -> AgentResult:
        prompt = f"MAP:\n{arch}\n\nISSUES:\n{issues}\n\nPATCH:\n{patch}"
        out = self.client.text(REPORTER_SYSTEM, prompt, max_tokens=8192)
        return AgentResult("reporter", out)
