"""Dinner-table argument line — make.fun entry.

One sentence, 1-180 characters: an unpopular food opinion written to
start an argument at the dinner table. Two hot takes in one breath,
because one ruined dinner deserves another.
"""

import os

ENTRY = (
    "Pineapple belongs on pizza, rendang is just curry with better PR, "
    "and anyone who disagrees is welcome to cook dinner themselves."
)
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
