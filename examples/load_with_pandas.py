
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
data_path = ROOT / "data" / "content_intent_records.csv"

df = pd.read_csv(data_path)

print("rows:", len(df))
print("pages:", sorted(df["page_slug"].unique())[:10])
print("top intent classes:")
print(df["intent_class"].value_counts().head(10).to_string())
