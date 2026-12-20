"""What the Fridge Grumbles at 2 AM.

One line, at most 139 characters: a complaint from the refrigerator itself,
door open in the dark, taking stock of what it has been made to keep.
An independent panel picked this grudge over the hot-sauce custody line and
the condiment witness-protection line; the 2 AM anchor was added in revision
so the hour is in the fridge's own mouth, not just implied.

The statement is stored word by word and assembled at run time, then written
to /output/entry.txt for the judge.
"""

import os

_WORDS = (
    "2", "AM.", "The", "crisper", "is", "a", "hospice", "with", "a",
    "humidity", "setting.", "Those", "carrots", "believed", "in", "you.",
    "I", "keep", "their", "last", "words", "at", "37", "degrees.",
)


def entry_text() -> str:
    """Assemble the complaint and hold it to the gate: 1..139 characters."""
    text = " ".join(_WORDS)
    assert 1 <= len(text) <= 139, len(text)
    assert "\n" not in text
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()
