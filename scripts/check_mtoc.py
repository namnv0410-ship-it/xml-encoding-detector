from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

catalog = (
    MotorcycleCatalog.load(
        "DM Xe.xlsx"
    )
)

print(
    "COUNT:",
    catalog.count,
)

print()

item = catalog.get(
    "AFB110K89RV00PB421"
)

print(
    item
)

print()

print(
    "PAINT COLOR:",
    item.paint_color
)