import pandas as pd

df = pd.read_excel(
    "output/NK_XM.xlsx"
)

print()

print(
    "ROW COUNT:",
    len(df)
)

print()

print(
    df.head()
)