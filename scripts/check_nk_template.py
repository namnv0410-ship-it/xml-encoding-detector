import pandas as pd


for file in [

    "NK XM 20.11.2026.xls",

    "NK MQC XM 20.11.2026.xls",

]:

    print()
    print("=" * 80)
    print(file)
    print("=" * 80)

    df = pd.read_excel(
        file,
        engine="xlrd",
    )

    print()

    print(
        df.columns.tolist()
    )

    print()

    print(
        df.head()
    )