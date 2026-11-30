"""Future forecasting: expected return rate for Jan-Jun 2026.

With only one year of data there is not enough history for a full seasonal model
(Holt-Winters needs two cycles), so this uses the simple seasonal-naive method:
each month of 2026 is forecast from the same month of 2025. The 95% band comes
from the sampling error of a monthly return rate and widens with each month ahead.
If you later collect 2+ years of data, replace this with Holt-Winters / Prophet.

Usage:  python src/forecast.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
stats = json.loads((OUT / "stats.json").read_text())

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
rates = np.array([stats["month"][str(m)] for m in range(1, 13)])
orders_per_month = stats["orders"] / 12

horizon = 6
fc = rates[:horizon]                                            # seasonal naive
se = np.sqrt(fc / 100 * (1 - fc / 100) / orders_per_month) * 100 * np.sqrt(2)
widen = 1 + 0.12 * np.arange(horizon)
lo, hi = fc - 1.96 * se * widen, fc + 1.96 * se * widen
expected_returns = int(round((fc / 100 * orders_per_month).sum()))

result = {"fc": np.round(fc, 1).tolist(), "lo": np.round(lo, 1).tolist(),
          "hi": np.round(hi, 1).tolist(), "exp": expected_returns}
(OUT / "forecast.json").write_text(json.dumps(result, indent=2))

labels = [f"{m} 25" for m in MONTHS] + [f"{m} 26" for m in MONTHS[:horizon]]
fig, ax = plt.subplots(figsize=(11, 4.5))
ax.plot(range(12), rates, color="#118DFF", marker="o", label="Actual return rate %")
ax.plot([11] + list(range(12, 12 + horizon)), [rates[-1]] + list(fc), color="#E66C37",
        marker="o", linestyle="--", label="Forecast")
ax.fill_between(range(12, 12 + horizon), lo, hi, color="grey", alpha=.25, label="95% interval")
ax.axvline(11.5, color="grey", linestyle=":")
ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels, rotation=45, fontsize=8)
ax.set_ylim(0, hi.max() + 4); ax.set_ylabel("Return rate (%)")
ax.set_title("Future forecasting: return rate, Jan-Jun 2026", loc="left", fontweight="bold")
ax.legend(frameon=False); fig.tight_layout()
fig.savefig(OUT / "forecast.png", dpi=150)
print("Forecast (%):", result["fc"], "| expected returns Jan-Jun:", expected_returns)
