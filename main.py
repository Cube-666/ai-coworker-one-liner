"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to /output/entry.txt, where the judge reads it.
"""

from pathlib import Path

LINE = (
    "My AI coworker brought nothing to the potluck "
    "but a spreadsheet ranking everyone's dish."
)


def main() -> None:
    """Write the entry text and echo it for a local run check."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
