"""It Works on My Machine: One Line Excuse (make.fun).

Writes one excuse line (<=200 chars) to /output/entry.txt.
"""

import os

LINE = (
    "It works on my machine because my laptop still has DEBUG=true, yesterday's cache, "
    "and a .env from March; production met all three at 9:04, in front of the CEO."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
