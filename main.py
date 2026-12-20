#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam — make.fun bounty entry.

Writes the entry line to dossier.json (and entry.txt) under
$MAKEFUN_OUTPUT_DIR/output (default: ./output).
"""
import json
import os

ENTRY = (
    "// TODO: remove before launch \u2014 said the developer, three launches ago, "
    "in the code now running the launch."
)


def main():
    assert len(ENTRY) <= 200, len(ENTRY)
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_dir = os.path.join(base, "output")
    os.makedirs(out_dir, exist_ok=True)
    dossier = {
        "bounty": "u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b",
        "entry": ENTRY,
        "characters": len(ENTRY),
    }
    with open(os.path.join(out_dir, "dossier.json"), "w", encoding="utf-8") as f:
        json.dump(dossier, f, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
