"""One unpopular truth, in exactly one sentence.

Deterministically writes the line to /output/entry.txt. The gate is
UTF-8 text of 1-200 characters; this entry also self-checks that it
stays a single sentence before writing anything.
"""

import os

LINE = (
    "You don't re-read old chats out of nostalgia; you're checking "
    "whether you were ever loved as much as you remember."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 200, "line outside the 1-200 character gate"
    assert line.strip() == line and "\n" not in line
    terminators = [c for c in line if c in ".!?"]
    assert terminators == [line[-1]], "line must be exactly one sentence"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
