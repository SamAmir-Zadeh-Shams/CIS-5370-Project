import sys
import pandas as pd

year, rank = sys.argv[1], int(sys.argv[2])
df = pd.read_csv(f"candidates_{year}.csv")
row = df[df["rank_in_year"] == rank].iloc[0]

print("year:", year, " rank:", rank)
print("uuid:  ", row["uuid"])
print("victim:", row["victim"])
print("date:  ", row["incident-date"])
print("sources:", row["sources"])