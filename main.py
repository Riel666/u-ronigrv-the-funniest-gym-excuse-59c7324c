"""One line: the funniest excuse for skipping the gym today, filed by the gym bag itself.

The program writes exactly that line and nothing else to /output/entry.txt.
"""

import os

TEXT = "My gym bag filed a restraining order: I carried it to the car three times this week and never once went inside."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
