import pandas as pd

df = pd.read_csv("data.csv")

df["result"] = df["marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print(df)
print("\nAverage Marks:", df["marks"].mean())
print("Topper:", df.loc[df["marks"].idxmax(), "name"])