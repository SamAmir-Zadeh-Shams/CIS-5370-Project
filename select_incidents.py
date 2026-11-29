import hashlib
import pandas as pd

UUID_COL = "uuid"
SECTOR_COL = "sector"
DATE_COL = "incident-date"
SECTOR_VALUE = "Healthcare"

df = pd.read_csv("data/incidents.csv")

print("Sector values in the dataset:")
print(df[SECTOR_COL].value_counts(dropna=False))

df = df[df[SECTOR_COL] == SECTOR_VALUE].copy()
if df.empty:
    raise SystemExit(f"No rows match sector == {SECTOR_VALUE!r}. Check the list above.")

df["year"] = pd.to_datetime(df[DATE_COL], errors="coerce").dt.year
print("\nHealthcare rows with unparseable dates:", df["year"].isna().sum())
df = df[df["year"].between(2020, 2023)]

df["uuid_sha256"] = df[UUID_COL].astype(str).apply(
    lambda u: hashlib.sha256(u.encode("utf-8")).hexdigest()
)
df = df.sort_values(["year", "uuid_sha256"])

keep = [UUID_COL, "victim", SECTOR_COL, DATE_COL, "sources", "year", "uuid_sha256"]
for year, group in df.groupby("year"):
    out = group[keep].reset_index(drop=True)
    out.insert(0, "rank_in_year", out.index + 1)
    out.to_csv(f"candidates_{year}.csv", index=False)
    print(year, "->", len(out), "candidates")