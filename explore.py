# SELF-ASSESSMENT
# 1. What does a boolean filter do? 
# A boolean filter asks a yes or no question for every row.
# For example "is the resion South?". Pandas gives gives us back a True of False for every row 
# and only the rows that are true are kept

# 2. df["revenue"] vs df[["revenue"]]
# A singe bracket df["revenue"] returns as a one column of values with is a Series.
# Double brackets df[["revenue"]] returns a DataFrame with one column with a list of names. 
# This difference matters because when a later step expects a DataFrame like selecting selecting various columns, saving to CSV, or calling DataFrame methods.
# But, a single list like a Series or column is for comparisons, filters, and math.

# 3. Why pandas instead pf Excel? 
# Pandas instead of Excel because everything is written as code. 
# It is repeatable and I can return the same steps on a new file of something like 5 million rows in seconds. 
# Bceuase of this, anyone can read the steps instead of going through the struggle of clicking by hand and hoping to remember what I did through everything. 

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