"""Build the interactive HTML dashboard (6 tabs) from the saved results.

Needs outputs/stats.json, outputs/forecast.json and outputs/predictive.json,
so run analysis.py, forecast.py and predictive.py first (or just run_all.py).
The page is one self-contained file: open it in any browser, no internet needed.

Usage:  python src/build_html.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"

data = {
    "st": json.loads((OUT / "stats.json").read_text()),
    "s2": {**json.loads((OUT / "forecast.json").read_text()),
           **json.loads((OUT / "predictive.json").read_text())},
}
template = (ROOT / "src" / "templates" / "dashboard_template.html").read_text()
target = ROOT / "dashboards" / "returns_dashboards.html"
target.parent.mkdir(exist_ok=True)
target.write_text(template.replace("__DATA__", json.dumps(data)))
print("Saved", target)
