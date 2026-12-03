"""Write the competition entry: one-line apology to /output/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

from pathlib import Path

ENTRY = "I'm sorry \u2014 I was completely certain I'd fixed your crash, and I had: just not yours, but the search box that was working perfectly."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-200")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
