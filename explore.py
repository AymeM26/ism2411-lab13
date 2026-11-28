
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