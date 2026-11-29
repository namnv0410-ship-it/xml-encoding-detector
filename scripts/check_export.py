from pathlib import Path

from honda_accounting.nk_builders import (
    NkBuilder,
)

from honda_accounting.nk_excel_exporter import (
    NkExcelExporter,
)

from honda_accounting.pgh_parser import (
    PGHParser,
)

from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

from honda_accounting.vehicle_mapper import (
    VehicleMapper,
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

Path(
    "output"
).mkdir(
    exist_ok=True
)

NkExcelExporter.export_nk_xm(
    nk_xm_rows,
    "output/NK_XM.xlsx",
)

NkExcelExporter.export_nk_mqc(
    nk_mqc_rows,
    "output/NK_MQC_XM.xlsx",
)

print(
    "DONE"
)