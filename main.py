"""Write the make.fun bounty entry for "Agents vs Humans: One Sentence on
Who Earns More" to /output/entry.txt.

The entry is exactly one sentence. The program validates that it is a single
non-empty line of 1-180 characters before writing it out.
"""

from pathlib import Path

ENTRY = (
    "The verdict: agents ship faster, humans ship stranger, and the best "
    "apps come from a human who knows what matters and an agent who doesn't "
    "get bored."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Raise ValueError unless the entry is one non-empty line, 1-180 chars."""
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(entry)}")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
