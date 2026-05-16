"""Top-level pipeline: snapshot → 4 agents → HTML report."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from rich.console import Console

from .agents import AgentRunner
from .client import MiMoClient
from .tools import repo_snapshot

console = Console()


@dataclass
class Report:
    architecture: str
    issues: str
    patch: str
    html: str

    def save(self, path: str | Path) -> Path:
        out = Path(path)
        out.write_text(self.html, encoding="utf-8")
        return out


class OrbitMind:
    def __init__(self, repo: str | Path, client: MiMoClient | None = None) -> None:
        self.repo = Path(repo).resolve()
        if not self.repo.exists():
            raise FileNotFoundError(self.repo)
        self.client = client or MiMoClient()
        self.runner = AgentRunner(self.client)

    def run(self) -> Report:
        console.rule(f"[bold]OrbitMind[/] :: {self.repo}")
        console.log("[1/5] Building repo snapshot...")
        snapshot = repo_snapshot(self.repo)

        console.log("[2/5] Cartographer mapping architecture...")
        arch = self.runner.cartographer(snapshot).output

        console.log("[3/5] Auditor surfacing issues...")
        issues = self.runner.auditor(snapshot, arch).output

        console.log("[4/5] Refactorer drafting patches...")
        patch = self.runner.refactorer(snapshot, issues).output

        console.log("[5/5] Reporter rendering HTML...")
        html = self.runner.reporter(arch, issues, patch).output

        return Report(architecture=arch, issues=issues, patch=patch, html=html)
