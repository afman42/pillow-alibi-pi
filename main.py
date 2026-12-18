#!/usr/bin/env python3
"""Write the pillow's alibi one-liner to entry.txt."""
import os

ENTRY_TEXT = (
    "Guilty? I muffled your alarm because after eight hours under your "
    "drooling head, I deserved one quiet morning and you deserved the "
    "consequences."
)


def write_entry(text: str = ENTRY_TEXT) -> None:
    """Write the entry text to entry.txt in the make.fun output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    write_entry()
