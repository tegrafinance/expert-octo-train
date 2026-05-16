"""`orbitmind <repo>` command."""
from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from .orchestrator import OrbitMind

app = typer.Typer(add_completion=False, help="Multi-agent codebase intelligence powered by MiMo.")
console = Console()


@app.command()
def run(
    repo: Path = typer.Argument(..., exists=True, file_okay=False, dir_okay=True, resolve_path=True),
    out: Path = typer.Option(Path("report.html"), "--out", "-o", help="Where to write the HTML report."),
) -> None:
    """Analyze REPO and write an HTML report."""
    mind = OrbitMind(repo=repo)
    report = mind.run()
    saved = report.save(out)
    console.print(f"\n[green]Report written to[/] {saved}")


if __name__ == "__main__":
    app()
