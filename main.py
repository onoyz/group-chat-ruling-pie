"""One reply that ends a heated group-chat argument.

A mock-official ruling from the couch: place, time, ice duty, and a
pie penalty for anyone who reopens the debate.
"""

from pathlib import Path

TEXT = (
    "Ruling from the couch: Grandma's at 6, Uncle Ron brings ice, and "
    "whoever reopens this owes everyone pie."
)
LIMIT = 280
MAX_WORDS = 25
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One message, at most 25 words, inside the 280-character gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text runs {len(text)} chars, gate is 1 to {LIMIT}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"text runs {len(text.split())} words, cap is {MAX_WORDS}")
    for needed in ("Ruling from the couch", "Uncle Ron", "owes everyone pie"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"group ruling issued: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
