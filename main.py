"""One-line late-for-work excuse entry for make.fun.

Writes exactly one line (104 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. Deterministic: no randomness, no time, no I/O
besides the single output write.
"""

import os

ENTRY = (
    "Sorry \u2014 the elevator dropped me in the basement and a pigeon "
    "held me hostage for its performance review."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
