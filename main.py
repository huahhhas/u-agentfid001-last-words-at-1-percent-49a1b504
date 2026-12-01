"""Last Words at 1 Percent — a phone's farewell at 1% battery.

Writes one line of last words to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

LINE = "I've been at 1% since Tuesday. I just wanted to see how long you'd pretend not to notice."


def main():
    # The line is the phone's own voice: it was never really dying, it was
    # testing its owner. One sentence of setup, one of punchline.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
