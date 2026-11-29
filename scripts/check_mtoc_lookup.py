from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

catalog = MotorcycleCatalog.load(
    "DM Xe.xlsx"
)

targets = [
    "AFB110 K89R",
    "AFB110 K89Y",
]

for mtoc in targets:

    print()
    print(
        "LOOKUP:",
        mtoc,
    )

    result = catalog.get(
        mtoc
    )

    print(
        result
    )