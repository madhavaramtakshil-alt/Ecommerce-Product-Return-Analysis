"""Predictive analysis: will an order be returned? (logistic regression)

Steps: one-hot encode the categorical columns -> train/test split (75/25) ->
fit logistic regression -> report AUC, accuracy, recall, precision ->
compare predicted vs actual return rate per category -> list key influencers.

Usage:  python src/predictive.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
df = pd.read_csv(ROOT / "data" / "ecommerce_returns_sample.csv", parse_dates=["order_date"])
month = df.order_date.dt.month

# ----- features -----
X = pd.get_dummies(df[["category", "age_group", "payment_method"]]).astype(float)
X["price"] = (df.price - df.price.mean()) / df.price.std()      # scaled price
X["season"] = month.isin([10, 11, 12, 1]).astype(float)         # festive / winter months
y = df.returned
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=7, stratify=y)

# ----- model -----
model = LogisticRegression(C=5, max_iter=2000).fit(X_train, y_train)
prob = model.predict_proba(X_test)[:, 1]
pred = (prob > 0.3).astype(int)          # threshold 0.3 because returns are the minority class
auc = roc_auc_score(y_test, prob)
acc, rec, prec = accuracy_score(y_test, pred), recall_score(y_test, pred), precision_score(y_test, pred)
print(f"AUC {auc:.2f} | accuracy {acc:.1%} | recall {rec:.1%} | precision {prec:.1%}")

# ----- predicted vs actual by category -----
test = df.loc[X_test.index].assign(p=prob)
order = df.groupby("category").returned.mean().sort_values(ascending=False).index
by_cat = (test.groupby("category").agg(actual=("returned", "mean"), predicted=("p", "mean")) * 100).loc[order]

# ----- key influencers: return rate of a segment vs the overall rate -----
overall = df.returned.mean() * 100
segments = {
    "category is Fashion": df[df.category == "Fashion"],
    "category is Footwear": df[df.category == "Footwear"],
    "payment_method is COD": df[df.payment_method == "Cash on Delivery"],
    "age_group is 18-24": df[df.age_group == "18-24"],
    "order month is Oct to Jan": df[month.isin([10, 11, 12, 1])],
    "price band is 5k+": df[df.price >= 5000],
}
lift = sorted(((name, d.returned.mean() * 100 / overall) for name, d in segments.items()), key=lambda t: -t[1])

result = {"auc": round(auc, 2), "acc": round(acc * 100, 1), "rec": round(rec * 100, 1), "prec": round(prec * 100, 1),
          "inf": [(n, round(v, 2)) for n, v in lift],
          "pc": {"a": by_cat.actual.round(1).to_dict(), "p": by_cat.predicted.round(1).to_dict()}}
(OUT / "predictive.json").write_text(json.dumps(result, indent=2))

# ----- chart -----
fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
names, vals = zip(*lift[::-1])
ax[0].barh(names, vals, color="#118DFF")
for i, v in enumerate(vals):
    ax[0].text(v, i, f" {v:.1f}x", va="center", fontsize=9)
ax[0].set_title("Key influencers (x times the average return rate)", loc="left", fontweight="bold", fontsize=10)
ax[0].set_xlim(0, max(vals) * 1.2)
x = np.arange(len(by_cat))
ax[1].bar(x - .2, by_cat.actual, .4, color="#118DFF", label="Actual")
ax[1].bar(x + .2, by_cat.predicted, .4, color="#E66C37", label="Predicted")
ax[1].set_xticks(x); ax[1].set_xticklabels(by_cat.index, rotation=25, ha="right", fontsize=8)
ax[1].set_title("Actual vs predicted return rate % (test set)", loc="left", fontweight="bold", fontsize=10)
ax[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(OUT / "predictive.png", dpi=150)
print("Saved predictive.png")
