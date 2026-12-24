"""Empty Mug, 3 PM: The Refill Text.

A make.fun bounty entry. Running this program writes the mug's
refill text (119 characters, inside the 159-character gate) to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR,
falling back to /output.
"""

import os

TEXT = (
    "3pm. The office plant just got watered. THE PLANT. "
    "I'm empty — refill me before I start photosynthesizing out of spite."
)


def main():
    # Gate guard: the sealed scorer wants 1-159 characters of real text.
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    assert TEXT.strip() == TEXT and "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
