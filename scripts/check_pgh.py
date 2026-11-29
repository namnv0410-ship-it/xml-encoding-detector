from honda_accounting.pgh_parser import (
    PGHParser,
)

sheet = (
    PGHParser()
    .parse(
        r"2611-X-0057454&22016.pdf"
    )
)

print()

print(
    "DELIVERY:",
    sheet.delivery_no
)

print(
    "COUNT:",
    len(
        sheet.vehicles
    )
)

print()

for vehicle in (
    sheet.vehicles
):
    print(vehicle)