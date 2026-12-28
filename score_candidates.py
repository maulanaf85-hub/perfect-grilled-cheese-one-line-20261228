"""Score candidate lines against the published judge brief.

Criteria, most important first: complete recipe (bread, cheese blend, fat
on the crust, low-and-slow heat and timing, one memorable trick), cookable
exactly as written, concrete detail, one real trick, one clean sentence.
Length for its own sake does not count, but unused characters are wasted
detail, so near-full lines earn a small bonus. Rival titles already crowd
plain frico crusts, Dijon whispers and cold-pan starts, so those tricks
earn less than the lid-on-to-melt / lid-off-to-crisp sequence.
"""

import re

BREADS = ["sourdough", "shokupan", "pullman", "brioche", "rye", "potato bread",
          "white bread", "country white"]
CHEESES = ["cheddar", "gruyere", "mozzarella", "american", "fontina",
           "comte", "gouda", "swiss", "parmesan", "monterey"]
CROWDED_TRICKS = ["frico", "dijon", "cold pan", "cold-pan"]


def score(line: str) -> tuple[int, list[str]]:
    low = line.lower()
    pts, why = 0, []
    if len(line) > 200 or len(line.encode()) > 200:
        return -999, ["over 200 chars/bytes"]
    if line.count(".") != 1 or not line.endswith(".") or "\n" in line:
        pts -= 30; why.append("not one clean sentence")
    bread = [b for b in BREADS if b in low]
    if bread: pts += 10; why.append(f"bread:{bread[0]}")
    if re.search(r"\d+\s?mm|1/2-inch|thick", low): pts += 4; why.append("bread thickness")
    cheeses = [c for c in CHEESES if c in low]
    pts += min(len(cheeses), 3) * 5
    if len(cheeses) >= 2: why.append(f"blend:{'+'.join(cheeses[:3])}")
    grams = re.findall(r"\d+g", low)
    pts += min(len(grams), 2) * 4
    if grams: why.append(f"grams:{','.join(grams)}")
    if "grated" in low: pts += 4; why.append("grated (even melt)")
    if "mayo" in low or "mayonnaise" in low: pts += 8; why.append("mayo crust")
    elif "butter" in low: pts += 7; why.append("butter crust")
    if "edge-to-edge" in low or "to the edges" in low or "to the corners" in low:
        pts += 4; why.append("coverage to edges")
    temp = re.search(r"(\d{3})F", line)
    if temp:
        pts += 8; why.append(f"pan {temp.group(1)}F")
        if 250 <= int(temp.group(1)) <= 300: pts += 3; why.append("low-and-slow range")
    times = re.findall(r"\d+ minutes?", low)
    pts += min(len(times), 3) * 4
    if times: why.append(f"times:{','.join(times)}")
    if "flip" in low: pts += 4; why.append("flip")
    # The sequencing trick: lid on to melt, lid off after flip to crisp.
    if ("lidded" in low or "lid on" in low or "under a lid" in low or "covered" in low) \
            and ("uncovered" in low or "lid off" in low or "bare" in low):
        pts += 12; why.append("TRICK lid-on melt -> lid-off crisp")
    elif "lid" in low or "covered" in low:
        pts += 5; why.append("lid only")
    if "to melt" in low and "to crisp" in low:
        pts += 4; why.append("melt/crisp purpose stated")
    if "rest 1 minute" in low or "rest 60" in low or "rack 1 minute" in low:
        pts += 4; why.append("1-min rest")
    if "diagonal" in low: pts += 3; why.append("diagonal cut")
    for t in CROWDED_TRICKS:
        if t in low: pts -= 3; why.append(f"crowded trick:{t}")
    if "low and slow" in low and not temp: pts -= 4; why.append("vague heat")
    if "until golden" in low and not times: pts -= 4; why.append("vague timing")
    # Small bonus for using the budget on detail, capped.
    pts += min(max(len(line) - 150, 0) // 10, 5)
    return pts, why


def main() -> None:
    text = open("CANDIDATES.md", encoding="utf-8").read()
    cands = re.findall(r"^\d+\.\s+(.+)$", text, re.M)
    ranked = sorted(((score(c)[0], len(c), i + 1, c, score(c)[1])
                     for i, c in enumerate(cands)), reverse=True)
    print(f"{len(cands)} candidates")
    for pts, n, i, c, why in ranked[:12]:
        print(f"\n#{i} score={pts} chars={n} bytes={len(c.encode())}")
        print(" ", c)
        print("  ", "; ".join(why))


if __name__ == "__main__":
    main()
