"""The 2027 Chaos Forecast Open — entry.

Writes one line (<= 140 chars) forecasting how chaotic the 2027
economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only.
"""

ENTRY = (
    "In 2027, a loaf of bread costs a day's wage, and the queue "
    "outside the shuttered bank stretches past the empty petrol station."
)

assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
assert "\n" not in ENTRY, "entry must be a single line"

import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
