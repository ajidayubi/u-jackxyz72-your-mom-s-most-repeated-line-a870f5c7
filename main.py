"""Emit one mother's most repeated line.

The line is built around one exact recurring ritual: the motorcycle key
left in a trouser pocket, the washing machine filter opened again, and
the rattling sound that tells the whole house what happened before anyone
says a word. It is a warning, a complaint, and a family catchphrase in
the rhythm an Indonesian mother would actually use at the door, with the
fridge top named as the one place the key is allowed to live.
"""

from pathlib import Path

LINE = (
    "Kunci motor taruh di atas kulkas, Nak, jangan di saku celana — "
    "Ibu sudah capek bongkar saringan mesin cuci tiap dengar bunyi "
    "klotak-klotak."
)
MAX_CHARS = 200
ENDERS = ".!?"


def validate(text):
    """Reject anything that is not one clean line within the gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must use single spaces and no outer whitespace")
    if text[-1] not in ENDERS:
        raise ValueError("entry must end like a spoken sentence")


def write_entry(text):
    """Write exactly the line, preferring /output and falling back locally."""
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


def main():
    validate(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
