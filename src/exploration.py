import pandas as pd

df = pd.read_csv("data/superstore.csv", encoding="latin1")

print(df.head())
df.info()

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
print(df.dtypes)