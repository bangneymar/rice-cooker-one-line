"""Write the rice cooker's one line to /output/entry.txt.

The line is baked in as a string constant. No network, no randomness,
no clock: both grader runs write the same bytes.
"""

from pathlib import Path

LINE = "Every night you lift my lid, poke one grain to test me, then eat half the pot standing up \u2014 and still ask where all the rice went."


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


MAX_CHARS = 140


def main() -> None:
    # Fail loudly rather than submit an over-long line to the gate.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    write_entry(Path("/output/entry.txt"), LINE)


if __name__ == "__main__":
    main()
