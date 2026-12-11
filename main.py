"""Restart Required to Update: The Honest One-Line Popup.

Writes a single honest popup line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output), UTF-8, no trailing newline.
"""

import os

LINE = "Restart required: your 40 unsaved tabs have been noted and will be sacrificed to a security patch you will never see."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
