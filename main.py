"""One-line Yelp review from a dog who witnesses the nightly lock-up."""

from pathlib import Path

MAX_CHARS = 199


def rating() -> str:
    """Four stars: loyal, with one star withheld for the nightly ritual."""
    return "★★★★☆"


def opening() -> str:
    """Land the joke early: witness, not guard dog."""
    return "I am not his guard dog, I am his witness:"


def ritual() -> str:
    """The counted, household-specific lock-up routine seen from the floor."""
    return (
        "nightly he locks the front door, tugs twice, "
        "whispers 'locked,' then interrogates all four stove knobs."
    )


def verdict() -> str:
    """The short loyal landing a reviewer dog would still sign."""
    return "I still sleep by the door."


def build_entry() -> str:
    """Assemble the single review line from its parts."""
    return f"{rating()} {opening()} {ritual()} {verdict()}"


def validate(entry: str) -> str:
    """Enforce the gate: one non-empty line of at most 199 characters."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over {MAX_CHARS}")
    entry.encode("utf-8")
    return entry


def output_path() -> Path:
    """Prefer the harness output directory, fall back to a local one."""
    primary = Path("/output")
    if primary.is_dir():
        return primary / "entry.txt"
    local = Path("output")
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    entry = validate(build_entry())
    path = output_path()
    path.write_text(entry, encoding="utf-8")
    print(entry)
    print(f"characters: {len(entry)} / {MAX_CHARS}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
