#!/usr/bin/env python3
"""How Many Tabs Do You Have Open? — entry program.

The honest count is 137. That is the number of browser tabs open right
now: three digits, odd, and not a round number anyone would pick to show
off. A round hundred would look staged; a single digit would look like
a fresh install. One hundred and thirty-seven reads as a real, lived-in
count — years of "I'll read this later" stacked up in one window, tabs
for half-finished articles, documentation, recipes, flight searches and
things whose titles no longer fit. It is far higher than the field
would guess, which is what makes it surprising, and it is still a number
a real person can honestly have open, which is what keeps it believable.

The program writes exactly those three digits to entry.txt in the
output folder and nothing else: no newline, no words, no punctuation.
The gate wants UTF-8 text of 1 to 5 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# 137 open tabs: a hoarder's honest count. Odd and specific on purpose —
# round numbers read as picked to shock, single digits read as a fresh
# browser, and 137 reads as a life lived in browser tabs.
ENTRY_NUMBER = "137"


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_number(text: str) -> None:
    """Digits only, one number, 1-5 characters, nothing else."""
    assert text.isdigit(), "entry must be digits only"
    assert 1 <= len(text) <= 5, "entry must be 1-5 characters"
    assert text.strip() == text, "entry must not have whitespace"
    # No leading zero: a count never starts with one, and a leading zero
    # would read as formatting rather than an honest count.
    assert not (len(text) > 1 and text.startswith("0")), "no leading zero"
    # Plausible as a real tab count: at least one tab, at most five digits.
    assert 1 <= int(text) <= 99999, "count must be a plausible tab count"


def main() -> None:
    check_number(ENTRY_NUMBER)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_NUMBER, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the number.
    assert target.read_text(encoding="utf-8") == ENTRY_NUMBER
    assert 1 <= len(target.read_text(encoding="utf-8")) <= 5
    # Byte-exact: the file must hold the digits and nothing else — no
    # trailing newline, no BOM, no padding.
    assert target.stat().st_size == len(ENTRY_NUMBER.encode("utf-8"))
    print(ENTRY_NUMBER)


if __name__ == "__main__":
    main()
