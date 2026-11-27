#!/usr/bin/env python3
"""Invent a Word We Need — entry program.

Writes one invented English word and its one-line definition to
/output/entry.txt. The gate requires UTF-8 text of 1 to 140 characters.
"""

import os

ENTRY = "scrollsent \u2014 the consent you give to terms and conditions you never read."
# Why this word: it names a gap every reader recognises at once (agreeing to
# terms nobody reads), it is sayable and spellable (scroll + consent, blended
# the way English grows words), and the definition lands in one reading with
# no example needed. Runner-up coinages were ghostwave, buzzcheck, snoozeplan,
# typeloop, crumbtip, wronghum and pageloop; scrollsent won because its gap is
# the most universal and its definition the most exact.


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
