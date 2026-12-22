"""Verify public aggregate statistics without loading any trading records."""
import csv
from pathlib import Path


def check(condition, label):
    if not condition:
        raise ValueError(label)


def verify_pairs():
    shared, base_only, filtered_only = 170, 159, 35
    base, filtered = shared + base_only, shared + filtered_only
    runs = [
        (base, 61 + 44, 127, 202, 31.91),
        (filtered, 61 + 13, 67, 138, 36.10),
        (179, 77, 62, 117, 43.02),
    ]
    for count, wins, early, late, rate in runs:
        check(count == early + late, "Duration totals")
        check(round(100 * wins / count, 2) == rate, "Win rate")
    check(sum(run[0] for run in runs) == 713, "Report count")
    check(abs(51.99 + 48.01 - 100) < 0.011, "Baseline loss")
    # All three components were rounded independently to two decimals.
    check(abs(51.99 + 13.19 - 65.174) < 0.015, "Filtered loss")
    loss_ratio = 65.174 / 100
    check(round((1 - filtered / base) * 100, 1) == 37.7, "Count reduction")
    check(round((1 - loss_ratio) * 100, 1) == 34.8, "Loss reduction")
    per_pair = loss_ratio * base / filtered
    check(round(per_pair * 100, 2) == 104.60, "Rounded loss index")
    print(f"Average loss per pair increased by {(per_pair - 1) * 100:.1f}%")


def verify_grid():
    with Path(__file__).with_name("sweep.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    grid = {(r["sample"], r["hold"], r["selectivity"]):
            (int(r["legs"]), float(r["loss_index"])) for r in rows}
    check(len(rows) == len(grid) == 18, "Grid size")
    for sample in ("A", "B"):
        for hold in ("short", "medium", "long"):
            low, mid, high = [grid[sample, hold, level]
                              for level in ("low", "medium", "high")]
            for column in (0, 1):
                check(low[column] > mid[column] > high[column] > 0,
                      f"Ordering in {sample} / {hold}")
            change = high[1] * low[0] / (low[1] * high[0]) - 1
            print(f"{sample} {hold}: loss per leg, high vs low {change:+.1%}")
            if sample == "A" and hold == "short":
                check(round(100 * change) == 26, "Short hold example")


if __name__ == "__main__":
    verify_pairs()
    verify_grid()
    print("Aggregate checks passed.")
