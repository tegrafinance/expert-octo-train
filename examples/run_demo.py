"""Programmatic example of running OrbitMind on a repo path."""
from __future__ import annotations

import sys
from pathlib import Path

from orbitmind import OrbitMind


def main() -> None:
    repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    mind = OrbitMind(repo=repo)
    report = mind.run()
    out = report.save("report.html")
    print(f"Report saved to {out}")
    print("Architecture (first 400 chars):")
    print(report.architecture[:400])


if __name__ == "__main__":
    main()
