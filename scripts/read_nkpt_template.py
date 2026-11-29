import pandas as pd

file = "NKPT 22.11.2026.xls"

xls = pd.ExcelFile(
    file,
    engine="xlrd",
)

print(
    xls.sheet_names
)

for sheet in xls.sheet_names:
    df = pd.read_excel(
        file,
        sheet_name=sheet,
        engine="xlrd",
        header=None,
    )

    print()
    print(sheet)
    for idx in range(0, 10):
        print()

        print(
            "ROW",
            idx
        )

        row = df.iloc[idx]

        for col, value in enumerate(row):
            if str(value) != "nan":
                print(
                    col,
                    value
                )
print()
print(
    "TOTAL ROWS:",
    len(df)
)