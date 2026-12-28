# 275°F Lid-On/Lid-Off: 60g Cheddar + 40g Gruyère, 3+2 Min — 1 Line, 197 Characters

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/maulanaf85-hub/perfect-grilled-cheese-one-line-20261228/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/maulanaf85-hub/perfect-grilled-cheese-one-line-20261228/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

Entry for the make.fun competition
[One-Line Recipe for the Perfect Grilled Cheese Sandwich](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b):
`main.py` writes one recipe sentence to `/output/entry.txt`.

> Thinly mayo two ½-inch sourdough slices, mound 60g grated sharp cheddar and 40g Gruyère to the edges, cook at 275°F 3 min lid on to melt, flip 2 min lid off to crisp, rest 1 minute, cut diagonally.

## How the line was chosen

48 candidate lines (all one sentence, all at most 200 characters) are in
`CANDIDATES.md`, scored by `score_candidates.py` against the published judge
brief: complete recipe first (bread, cheese blend, fat on the crust,
low-and-slow heat and timing, one memorable trick), then cookable exactly
as written, concrete detail, and one clean sentence.

Rival entries already crowd plain mayo-sourdough, Parmesan frico crusts,
Dijon whispers and cold-pan starts, so the winner's trick is sequencing:
**lid on to melt, lid off to crisp**. The lid's steam melts the middle at
a low 275°F without scorching the crust; after the flip the lid stays off
so bare heat re-crisps what the steam softened. Supporting detail is all
cookable as written: a thin mayo film (thick mayo fries greasy), ½-inch
sourdough, grated cheese by weight mounded to the edges so no bite is
bread-only, 3 + 2 minutes, a 1-minute rest so the pull survives the
diagonal cut.

The final line is 197 characters and exactly 200 UTF-8 bytes (the ½, è
and ° signs are multibyte), with no trailing newline, so it passes the
200 limit whether the gate counts characters or bytes. `main.py` is
deterministic and was verified with the grader's flags,
`python3 -P -s main.py`.
