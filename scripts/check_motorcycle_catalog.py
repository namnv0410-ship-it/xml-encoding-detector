from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

catalog = MotorcycleCatalog.load(
    "DM Xe.xlsx"
)

print(
    "TOTAL:",
    len(
        catalog._items
    )
)

print()

for idx, (
    key,
    value,
) in enumerate(
    catalog._items.items()
):

    print(
        "KEY:",
        key
    )

    print(
        value
    )

    print()

    if idx >= 20:
        break