"""Restart Required to Update: The Honest One-Line Popup.

Writes a single honest popup line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output), UTF-8, no trailing newline.
"""

import os

LINE = "Restart required in 15 seconds. Your video render is at 99% after 6 hours and 40 unsaved tabs. The update adds a 'New' badge to an app you uninstalled in 2023. [Restart now] [Start over]"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
