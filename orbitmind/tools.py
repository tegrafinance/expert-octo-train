"""Filesystem + repo inspection tools exposed to agents."""
from __future__ import annotations

import subprocess
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next", "target"}
TEXT_EXTS = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".kt", ".rb",
    ".php", ".c", ".cpp", ".h", ".hpp", ".cs", ".swift", ".sh", ".yaml", ".yml",
    ".toml", ".json", ".md", ".html", ".css", ".scss", ".sql",
}


def list_repo(root: Path) -> list[Path]:
    """Return text-ish files in repo, skipping vendored / generated dirs."""
    files: list[Path] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix.lower() in TEXT_EXTS or p.name in {"Dockerfile", "Makefile"}:
            files.append(p)
    return sorted(files)


def read_file(path: Path, max_bytes: int = 200_000) -> str:
    try:
        data = path.read_bytes()[:max_bytes]
        return data.decode("utf-8", errors="replace")
    except OSError as e:
        return f"<error reading {path}: {e}>"


def repo_snapshot(root: Path, byte_budget: int = 2_500_000) -> str:
    """Concatenate all source files into one big string, capped by a byte budget."""
    out: list[str] = []
    used = 0
    for f in list_repo(root):
        rel = f.relative_to(root).as_posix()
        body = read_file(f)
        chunk = f"\n\n===== FILE: {rel} =====\n{body}"
        if used + len(chunk) > byte_budget:
            out.append(f"\n\n[truncated at {byte_budget} bytes — repo larger than budget]")
            break
        out.append(chunk)
        used += len(chunk)
    return "".join(out)


def grep(pattern: str, root: Path) -> str:
    try:
        r = subprocess.run(
            ["grep", "-RIn", "--exclude-dir=.git", pattern, str(root)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return r.stdout[:20_000]
    except (subprocess.SubprocessError, FileNotFoundError) as e:
        return f"<grep failed: {e}>"
