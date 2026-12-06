"""Quantum One-Liner Sprint entry.

Writes exactly one line -- a joke spoken by a quantum computer -- to
/output/entry.txt.

Deterministic: no randomness, no network access, no clock. The line is a
constant; every run writes the same bytes.
"""

import os

LINE = "My qubit went to therapy. It came back a classical bit \u2014 one opinion, firm boundaries, and absolutely no sense of wonder left."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The entry is one line of 1-280 characters, no embedded newline.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE, "line must be a single line"
    text = LINE + "\n"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read the file back and verify it is byte-for-byte what we intended.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "round-trip mismatch"
    # Exactly one newline in the file: the trailing one. Nothing else.
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    print("wrote {} chars to {}".format(len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
