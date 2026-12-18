"""The 3-Minute Barista: one cold brew concentrate formula line.

A 1:8 concentrate, steeped 16 hours, diluted 1 part brew to 2 parts
water for serving. Written to entry.txt in the output directory.
"""

import os

LINE = (
    "100g coffee, 800g water (1:8). Grind like coarse salt. "
    "Stir in jar to wet grounds; cover. Steep 16h at room temp. "
    "Filter without squeezing. Dilute 1 part brew with 2 parts water."
)


def main():
    # Gate check: one line within the 180-character formula limit.
    assert "\n" not in LINE and 1 <= len(LINE.strip()) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
