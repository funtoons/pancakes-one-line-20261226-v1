"""One-Line Recipe for the Perfect Pancakes (make.fun entry).

Writes exactly one line — a complete, cookable pancake recipe of at
most 200 characters — to /output/entry.txt. Deterministic, offline,
standard library only. The winning line was chosen from seven
candidates in CANDIDATES.md: whipped egg whites folded in after the
rest give the height, so the last beat reverses the ingredient list
(air added last, not powder added first, is the lift).
"""

import os

LINE = (
    "250g flour:300ml buttermilk, 2t baking powder, ½t soda, 2 yolks, "
    "40g melted butter; rest 10min, fold 2 soft-peak whites, fry 80ml, "
    "180°C pan, flip at open bubbles—air last, not powder first, lifts."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
