import pandas as pd

df = pd.read_excel(
    "DM Xe.xlsx",
    engine="openpyxl",
)

print(
    df.columns.tolist()
)