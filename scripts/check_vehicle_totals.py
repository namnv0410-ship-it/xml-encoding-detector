from honda_accounting.pgh_parser import (
    PGHParser,
)

from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

from honda_accounting.vehicle_mapper import (
    VehicleMapper,
)

from honda_accounting.vehicle_validator import (
    VehicleValidator,
)

sheet = (
    PGHParser()
    .parse(
        r"2611-X-0057454&22016.pdf"
    )
)

catalog = (
    MotorcycleCatalog.load(
        "DM Xe.xlsx"
    )
)

mapper = (
    VehicleMapper(
        catalog
    )
)

mapped = [
    mapper.map_vehicle(v)
    for v in sheet.vehicles
]

result = (
    VehicleValidator
    .calculate_totals(
        mapped
    )
)

print(
    result
)