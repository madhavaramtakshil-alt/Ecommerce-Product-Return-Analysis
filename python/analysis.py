"""SQL + Python analysis and dashboards.

1. Loads the CSV into a SQLite table called returns_data
2. Answers each business question with a SQL query (GROUP BY)
3. Draws four dashboard pages (PNG) with matplotlib / seaborn
4. Saves the numbers to outputs/stats.json (used by the forecast, model and HTML steps)

Usage:  python src/analysis.py
"""
import json
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data" / "ecommerce_returns_sample.csv"
OUT = ROOT / "outputs"
BLUE, ORANGE, NAVY, GREY = "#118DFF", "#E66C37", "#0F172A", "#64748B"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# ---------- 1. load + clean ----------
df = pd.read_csv(CSV, parse_dates=["order_date"])
df = df.drop_duplicates("order_id")
df["return_reason"] = df["return_reason"].fillna("")
print("Rows:", len(df), "| missing values:", int(df.isna().sum().sum()))

con = sqlite3.connect(":memory:")
df.assign(order_date=df.order_date.dt.strftime("%Y-%m-%d")).to_sql("returns_data", con, index=False)


def q(sql):
    """Run a SQL query and return a DataFrame."""
    return pd.read_sql(sql, con)


# ---------- 2. business questions in SQL ----------
rate = "ROUND(AVG(returned) * 100, 1)"
kpi = q("""SELECT COUNT(*) AS orders, SUM(returned) AS returns,
                  ROUND(AVG(returned) * 100, 1) AS rate,
                  SUM(CASE WHEN returned = 1 THEN price ELSE 0 END) AS value
           FROM returns_data""").iloc[0]
by_cat = q(f"SELECT category, {rate} AS rate FROM returns_data GROUP BY category ORDER BY rate DESC")
by_reason = q("""SELECT return_reason, COUNT(*) AS n FROM returns_data
                 WHERE returned = 1 GROUP BY return_reason ORDER BY n DESC""")
by_age = q(f"SELECT age_group, {rate} AS rate FROM returns_data GROUP BY age_group ORDER BY age_group")
by_pay = q(f"SELECT payment_method, {rate} AS rate FROM returns_data GROUP BY payment_method ORDER BY rate DESC")
by_brand = q(f"SELECT brand, {rate} AS rate FROM returns_data GROUP BY brand ORDER BY rate DESC")
by_month = q(f"""SELECT CAST(strftime('%m', order_date) AS INTEGER) AS month, COUNT(*) AS orders,
                        SUM(returned) AS returns, {rate} AS rate
                 FROM returns_data GROUP BY month ORDER BY month""")
by_band = q(f"""SELECT CASE WHEN price <= 500 THEN '<500' WHEN price <= 1500 THEN '500-1.5k'
                             WHEN price <= 5000 THEN '1.5k-5k' ELSE '5k+' END AS band,
                       {rate} AS rate, MIN(price) AS lo
                FROM returns_data GROUP BY band ORDER BY lo""")
cat_reason = q("""SELECT category, return_reason, COUNT(*) AS n FROM returns_data
                  WHERE returned = 1 GROUP BY category, return_reason""")

# ---------- 3. dashboards ----------
sns.set_theme(style="whitegrid", rc={"axes.spines.top": False, "axes.spines.right": False})


def barh(ax, data, x, y, title, fmt="{:.1f}%"):
    colors = [ORANGE if i == 0 else BLUE for i in range(len(data))]
    ax.barh(data[y][::-1], data[x][::-1], color=colors[::-1])
    for i, v in enumerate(data[x][::-1]):
        ax.text(v, i, " " + fmt.format(v), va="center", fontsize=8)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=10)
    ax.set_xticks([]); ax.grid(False)


def columns(ax, data, x, title):
    top = data["rate"].max()
    ax.bar(data[x], data["rate"], color=[ORANGE if v == top else BLUE for v in data["rate"]], width=.6)
    for i, v in enumerate(data["rate"]):
        ax.text(i, v + .3, f"{v:.1f}%", ha="center", fontsize=8)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=10)
    ax.set_ylim(0, top * 1.2); ax.tick_params(axis="x", labelsize=8)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150)
    plt.close(fig)
    print("Saved", name)


OUT.mkdir(exist_ok=True)

# page 1: overview
fig = plt.figure(figsize=(12, 6))
gs = fig.add_gridspec(2, 4, height_ratios=[.35, 1])
for i, (label, val) in enumerate([("Total orders", f"{int(kpi.orders):,}"), ("Returned orders", f"{int(kpi.returns):,}"),
                                  ("Return rate", f"{kpi.rate}%"), ("Refund value (Rs)", f"{kpi.value / 1e5:.2f} L")]):
    a = fig.add_subplot(gs[0, i]); a.axis("off")
    a.text(.5, .6, val, ha="center", fontsize=22, fontweight="bold", color=NAVY)
    a.text(.5, .15, label, ha="center", fontsize=10, color=GREY)
barh(fig.add_subplot(gs[1, :2]), by_cat, "rate", "category", "Return rate by category")
a = fig.add_subplot(gs[1, 2:])
a.plot(by_month.month, by_month.rate, color=BLUE, marker="o")
a.set_xticks(range(1, 13)); a.set_xticklabels(MONTHS, fontsize=8); a.set_ylim(0)
a.set_title("Return rate by month (%)", loc="left", fontweight="bold", fontsize=10)
save(fig, "dashboard_1_overview.png")

# page 2: reasons
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
barh(ax[0], by_reason, "n", "return_reason", "Why customers return products (orders)", "{:.0f}")
heat = cat_reason.pivot(index="category", columns="return_reason", values="n").fillna(0).astype(int)
heat = heat.loc[by_cat.category]
sns.heatmap(heat, annot=True, fmt="d", cmap="Blues", cbar=False, ax=ax[1])
ax[1].set_title("Category vs reason (count)", loc="left", fontweight="bold", fontsize=10)
ax[1].set_xlabel(""); ax[1].set_ylabel(""); ax[1].tick_params(axis="x", rotation=35, labelsize=8)
save(fig, "dashboard_2_reasons.png")

# page 3: customer and price
fig, ax = plt.subplots(1, 3, figsize=(13, 4.5))
columns(ax[0], by_band, "band", "Return rate by price band (Rs)")
columns(ax[1], by_age, "age_group", "Return rate by age group")
columns(ax[2], by_pay.replace({"Cash on Delivery": "COD"}), "payment_method", "Return rate by payment method")
save(fig, "dashboard_3_customer_price.png")

# page 4: brands and seasonality
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
barh(ax[0], by_brand, "rate", "brand", "Return rate by brand")
ax[1].bar(by_month.month, by_month.orders, color="#CBD5E1", label="Orders")
ax[1].bar(by_month.month, by_month.returns, color=ORANGE, label="Returns")
ax[1].set_xticks(range(1, 13)); ax[1].set_xticklabels(MONTHS, fontsize=8); ax[1].legend(frameon=False)
ax[1].set_title("Orders vs returns per month", loc="left", fontweight="bold", fontsize=10)
save(fig, "dashboard_4_brands_seasonality.png")

# ---------- 4. save numbers ----------
stats = {
    "orders": int(kpi.orders), "returns": int(kpi.returns), "rate": float(kpi.rate), "value": int(kpi.value),
    "cat": dict(zip(by_cat.category, by_cat.rate)),
    "reason": dict(zip(by_reason.return_reason, by_reason.n.astype(int))),
    "age": dict(zip(by_age.age_group, by_age.rate)),
    "pay": dict(zip(by_pay.payment_method, by_pay.rate)),
    "brand": dict(zip(by_brand.brand, by_brand.rate)),
    "month": {str(m): r for m, r in zip(by_month.month, by_month.rate)},
    "month_orders": {str(m): int(o) for m, o in zip(by_month.month, by_month.orders)},
    "band": dict(zip(by_band.band, by_band.rate)),
}
(OUT / "stats.json").write_text(json.dumps(stats, indent=2))
print("Saved stats.json | overall return rate:", stats["rate"], "%")
