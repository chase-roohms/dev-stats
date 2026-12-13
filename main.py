#!/usr/bin/env python3

import subprocess
import sys
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "src"
    subprocess.run([sys.executable, str(src / "export-github-stats-history.py")], check=True)
    subprocess.run([sys.executable, str(src / "plot-github-stats-history.py")], check=True)


if __name__ == "__main__":
    main()
