
import pandas as pd

print("---Exercise 1: Load it---")
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print("shape:", df.shape)
print("columns:", df.columns.tolist())
print(df.dtypes)

print("\n--- Exercise 2: Filter by region---")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

print("\n--- Exercise 3: Top 5 by revenue---")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

print("\n--- Exercise 4: Two condition filter---")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

print("\n--- Exercise 5: A new column---")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

print("\n--- Exercise 6: Unique values---")
print(df["region"].unique())
print(df["region"].value_counts(dropna=False))

print("\n--- Exercise 7: Select Columns---")
subset = df[["region", "product", "revenue"]]
print(subset.shape)

print("\n--- Exercise 8: Save---")
df.to_csv("data/explored.csv", index=False)
print("Saved data/explored.csv")