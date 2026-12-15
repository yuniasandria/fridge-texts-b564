#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line from a fridge to its owner."""

import os

LINE = (
    "3:04 a.m. You're eating shredded cheese straight from the bag again, "
    "in handfuls, like a raccoon with a mortgage. I say nothing. "
    "I just keep it cold for you."
)


def output_path():
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    # The sealed gate accepts 1 to 160 characters; fail loudly instead of
    # ever writing an entry that would score Valid = 0.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line is {len(LINE)} characters, gate is 1-160")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
