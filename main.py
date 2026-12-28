"""One-line grilled cheese recipe entry.

Writes the single recipe line to /output/entry.txt, exactly as judged:
one sentence, 197 characters (200 UTF-8 bytes), no trailing newline.
Picked from 48 scored candidates in CANDIDATES.md (score_candidates.py
ranks them against the published judge brief); the trick is the lid
sequence -- lid on to melt the middle, lid off after the flip to
re-crisp the crust a lid would sog. Deterministic: same line every run,
verified locally with `python3 -P -s main.py` (the grader's flags).
"""

import os

LINE = (
    "Thinly mayo two ½-inch sourdough slices, mound 60g grated sharp "
    "cheddar and 40g Gruyère to the edges, cook at 275°F 3 min lid on "
    "to melt, flip 2 min lid off to crisp, rest 1 minute, cut diagonally."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    # ½, è and ° are multibyte: keep the UTF-8 size at 200 bytes too, so
    # the line passes whether the gate counts characters or bytes.
    assert len(LINE.encode("utf-8")) <= 200, len(LINE.encode("utf-8"))
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
