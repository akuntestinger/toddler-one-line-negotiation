"""Write a toddler's one-line negotiation to entry.txt.

The entry treats dinner-table broccoli as a tiny forest: eating the
"trees" would leave the baby dinosaurs hiding in them exposed to the
child's own big, scary fork. It is a single earnest line of toddler
logic, offered as a serious reason to be excused from eating them.
"""

import os

LINE = (
    "I can't eat the broccoli trees, Mama, the baby dinosaurs "
    "will have nowhere to hide from my big scary fork."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
