import pandas as pd

df = pd.read_excel(
    "DM Xe.xlsx",
    engine="openpyxl",
)

mask = df.astype(str).apply(
    lambda col:
    col.str.contains(
        "AFB110",
        case=False,
        na=False,
    )
)

result = df[
    mask.any(axis=1)
]

print(result)