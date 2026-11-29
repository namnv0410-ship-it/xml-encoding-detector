from honda_accounting.catalog_loader import (
    PartCatalog,
)

catalog = (
    PartCatalog.load(
        "DM PT.xlsx"
    )
)

item = catalog.get(
    "19105-K0R-V00"
)

print(item)