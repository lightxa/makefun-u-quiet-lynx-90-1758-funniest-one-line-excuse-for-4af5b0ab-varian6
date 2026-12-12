"""Funniest one-line excuse for being late.

The joke is a tiny negotiation that escalates past all reason:
an alarm makes an offer, the narrator counters, the alarm asks
for collateral, and the bargain costs the narrator everything.
The punchline is deliberately saved for the final word.
"""

from pathlib import Path


def build_entry() -> str:
    """Assemble the single excuse line from its beats."""
    opening = "Sorry I'm late: my 6 a.m. alarm offered five more minutes,"
    counter = " I countered with ten, it demanded my weekend as collateral,"
    landing = " and somehow I negotiated myself out of a job."
    return opening + counter + landing


def validate(entry: str) -> str:
    """Enforce the gate: one line, 1 to 200 characters, not blank."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-200")
    return entry


def output_path() -> Path:
    """Prefer the harness path, fall back to a local output folder."""
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path("output")
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    entry = validate(build_entry())
    target = output_path()
    target.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {target}")


if __name__ == "__main__":
    main()
