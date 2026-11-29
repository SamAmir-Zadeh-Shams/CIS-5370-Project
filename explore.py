import pandas as pd

df = pd.read_csv("data/incidents.csv")

print("Shape:", df.shape)
print("\nColumns:")
for c in df.columns:
    print(" -", c)

print("\nFirst 3 rows:")
print(df.head(3).T)

for guess in ["uuid", "sector", "incident-date", "incident_date", "date"]:
    print(guess, "->", guess in df.columns)