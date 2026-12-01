"""Entry for make.fun "The Useless Invention Pitch Tank".

Writes a single-line pitch (200 characters or fewer) for a completely
useless everyday invention to /output/entry.txt, where the house judge
compares it pairwise against the other entries.

The pitch: a SatNav that only ever routes you home. It never gets lost,
because it never lets you leave -- a named made-up object, a plain
everyday job it fails to improve, delivered straight-faced to an
investor, closing on its strongest beat.
"""

import os

PITCH = (
    "Investors, we're seeking $3 million for the SatNav that reroutes "
    "you to your own driveway, in any city, every time. It never gets "
    "lost, because it never lets you leave."
)


def main() -> None:
    text = PITCH.strip()
    # The gate counts every character in entry.txt, so validate the exact
    # bytes we are about to write -- and write no trailing newline.
    if text != PITCH:
        raise ValueError("pitch has leading/trailing whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"pitch is {len(text)} characters, must be 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
