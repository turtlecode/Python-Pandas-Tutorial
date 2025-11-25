import pandas as pd

df = pd.DataFrame({
    "Name": ["John", "Emma", "Michael"],
    "Age": [25, 30, 22]
})

print(df)

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")
print(df.head())

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

print("Head:")
print(df.head())

print("\nTail:")
print(df.tail())

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

print(df["Name"])
print(df[["Name", "Age", "City"]])

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

print(df[df["Age"] > 25])

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df["DoubleAge"] = df["Age"] * 2
print(df)

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df["DoubleAge"] = df["Age"] * 2

df = df.drop("DoubleAge", axis=1)
print(df)

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df.loc[1, "Age"] = None
df.loc[3, "City"] = None

print("Missing value count:")
print(df.isnull().sum())

print("\nFill missing values with defaults:")
df_filled = df.fillna({"Age": 0, "City": "Unknown"})
print(df_filled)

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

print(df.groupby("Name")["Score"].mean())

-----------------------------------------

import pandas as pd

df = pd.read_csv("data.csv")

df.to_csv("output.csv", index=False)
print('Saved CSV as "output.csv"')








