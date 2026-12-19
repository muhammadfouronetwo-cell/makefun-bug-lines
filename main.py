"""Entry: self-incriminating bug-report subject line.

Judge wants it sharp, one breath, funny to a general audience and
unmistakably the reporter's own fault, so the subject opens with
"Bug:" and the confession ("I clicked") lands in the same breath.
"""
from pathlib import Path

ENTRY = (
    "Bug: app deleted my work after I clicked 'Delete all my work' "
    "to see if it meant it"
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(text: str) -> str:
    """Enforce the brief: Bug: prefix, one breath, explicit fault."""
    if not text.startswith("Bug:"):
        raise ValueError("subject line must open with Bug:")
    if "\n" in text or len(text) > MAX_CHARS:
        raise ValueError("subject line must fit in one breath")
    if "I clicked" not in text:
        raise ValueError("reporter fault must be explicit")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"bug-lines ready ({len(final)} chars): {final}")


if __name__ == "__main__":
    main()
