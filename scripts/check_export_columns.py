import pandas as pd

sample = pd.read_excel(
    "NK XM 20.11.2026.xls",
    engine="xlrd",
)

exported = pd.read_excel(
    "output/NK_XM.xlsx",
)

print()

print(
    "SAMPLE"
)

for col in sample.columns:
    print(col)

print()

print(
    "EXPORTED"
)

for col in exported.columns:
    print(col)