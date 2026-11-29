from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

catalog = (
    MotorcycleCatalog.load(
        "DM Xe.xlsx"
    )
)

keyword = "AIR"

count = 0

for key, value in (
    catalog._items.items()
):
    model_name = str(
        value["model_name"]
    )

    if (
        keyword.lower()
        in model_name.lower()
    ):
        print("=" * 50)

        print(
            "KEY:",
            key,
        )

        print(value)

        count += 1

        if count >= 10:
            break