"""Grader reproduction: run main.py twice, require deterministic exact line."""

import os
import subprocess
import sys

EXPECTED = (
    "Spaghetti, guanciale, egg yolks: crisp guanciale, whisk yolks with "
    "starchy pasta water, toss off heat 30 seconds — carbonara silk that "
    "clings, never scrambles."
)


def run_once() -> str:
    subprocess.run([sys.executable, "main.py"], check=True)
    path = "/output/entry.txt" if os.path.exists("/output/entry.txt") else "output/entry.txt"
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main() -> None:
    first = run_once()
    second = run_once()
    assert first == second, "non-deterministic output"
    assert first == EXPECTED + "\n", repr(first)
    lines = first.splitlines()
    assert len(lines) == 1, lines
    assert 1 <= len(lines[0]) <= 160, len(lines[0])
    print(f"PASS len={len(lines[0])} deterministic exact one-line")


if __name__ == "__main__":
    main()
