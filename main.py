"""The funniest excuse for why the printer never works when you need it.

Writes one excuse line (1-160 characters) to /output/entry.txt.
"""

import os

EXCUSE = (
    "It says it's out of paper, but I can see the paper, "
    "and it can see me seeing the paper."
)


def main() -> None:
    # Gate: one line, 1-160 characters, matching RULES.txt.
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
