"""Run the whole project in order:  python run_all.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = ["generate_data.py",   # 1. sample dataset -> data/
         "run_sql.py",         # 2. SQL scripts (DDL, DML, DQL, TCL, views) -> outputs/sql_output.txt
         "analysis.py",        # 3. SQL queries + dashboards (PNG) + stats.json
         "forecast.py",        # 4. future forecasting
         "predictive.py",      # 5. predictive model
         "build_html.py"]      # 6. HTML dashboard -> dashboards/

for step in STEPS:
    print(f"\n>>> {step}")
    subprocess.run([sys.executable, str(ROOT / "src" / step)], check=True)
print("\nAll done. Open dashboards/returns_dashboards.html in a browser.")
