import csv
from decimal import Decimal, ROUND_HALF_UP
from math import pi
from pathlib import Path
from statistics import mean, median

with (Path(__file__).resolve().parents[1] / "data/measurements.csv").open(encoding="utf-8-sig") as f:
    header, *rows = csv.reader(f)
assert len(rows) == 24
for j in (3, 4):
    for label in ("", "外徑", "段長"):
        delta = [Decimal(r[j]) - Decimal(r[2]) for r in rows if label in r[1]]
        errors = list(map(abs, delta))
        bias = mean(delta).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
        mae = mean(errors).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
        print(header[j], label or "全部", "MAE", mae, "median", median(errors),
              "max", max(errors), "<=0.30", sum(e <= Decimal("0.30") for e in errors), "/", len(errors),
              "bias", bias, "low", sum(x < 0 for x in delta),
              "high", sum(x > 0 for x in delta), "equal", delta.count(0),
              ">0.50", sum(e > Decimal("0.50") for e in errors))

# Interior ribs plus two half boundary ribs. Each opening has four R0.50 corners.
x = 200 - 39 * 1.0 - 1.2
y = 100 - 19 * 1.12 - 1.2
area = x*y - 40*20*(4-pi)*0.50**2
print("Open area", format(area/20000, ".2%"))
