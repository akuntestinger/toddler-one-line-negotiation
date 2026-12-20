"""Write a toddler's one-line negotiation to entry.txt.

The entry treats dinner-table broccoli as a tiny forest: eating the
"trees" would leave the baby dinosaurs hiding in them exposed to the
child's own big, scary fork. It is a single earnest line of toddler
logic, offered as a serious reason to be excused from eating them.
"""

import os
import unicodedata

LINE = (
    "I can't eat the broccoli trees, Mama, the baby dinosaurs "
    "will have nowhere to hide from my big scary fork."
)

MAX_ENTRY_CHARS = 120


def validate_entry(text: str) -> None:
    """Reject anything that is not one clean, printable line.

    Explicit checks (rather than ``assert``) so validation still runs
    when Python is invoked with ``-O``.
    """
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # Category "C*" covers control/format characters, which includes
    # newlines and carriage returns, so this also enforces one line.
    if any(unicodedata.category(ch).startswith("C") for ch in text):
        raise ValueError("entry must be a single line of printable text")


def main() -> None:
    validate_entry(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
