"""Write one 5 A.M. alarm-clock text to the entry output file.

The clock is cheerful, faintly smug, and entirely unrepentant: it offers
no coffee and no comfort, only the news that morning has arrived anyway.
Running this module stores that single line, preferring the shared
/output directory when it can be used.
"""

from pathlib import Path

TEXT = (
    "It's 5 a.m., the floor is cold, the coffee is theoretical, "
    "and I regret nothing."
)


def output_candidates() -> tuple[Path, Path]:
    """Return output locations in order of preference."""
    return Path("/output/entry.txt"), Path("output/entry.txt")


def save_text() -> Path:
    """Write the alarm text to the best available output location."""
    for candidate in output_candidates():
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(TEXT + "\n", encoding="utf-8")
        except OSError:
            continue
        return candidate
    raise OSError("no writable output location found")


if __name__ == "__main__":
    save_text()
