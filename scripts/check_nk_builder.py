from honda_accounting.nk_builders import (
    NkBuilder,
)

from honda_accounting.vehicle_mapper import (
    VehicleMapper,
)

from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

from honda_accounting.pgh_parser import (
    PGHParser,
)


class FakeInvoice:

    invoice_no = "297031"

    invoice_serial = "K26THM"

    invoice_date = "2026-11-20"

    delivery_no = "2611-X-0057454"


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

vehicles = [
    mapper.map_vehicle(v)
    for v in sheet.vehicles
]

invoice = FakeInvoice()

nk_xm_rows = (
    NkBuilder
    .build_nk_xm_rows(
        invoice,
        vehicles,
    )
)

nk_mqc_rows = (
    NkBuilder
    .build_nk_mqc_rows(
        invoice,
        vehicles,
    )
)

print()

print(
    nk_xm_rows[0]
)

print()

print(
    nk_mqc_rows[0]
)