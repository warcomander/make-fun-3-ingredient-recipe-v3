"""Carbonara silk, never scrambles — one-line 3-ingredient recipe entry."""

import os

LINE = (
    "Spaghetti, guanciale, egg yolks: crisp guanciale, whisk yolks with "
    "starchy pasta water, toss off heat 30 seconds — carbonara silk that "
    "clings, never scrambles."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    # Revision: fall back if /output exists but is not writable, not only
    # when creating it fails — the grader sandbox owns /output, a plain
    # local checkout may not.
    for out in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("no writable output path")


if __name__ == "__main__":
    main()
