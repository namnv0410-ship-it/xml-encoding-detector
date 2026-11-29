from honda_accounting.xml_parser import (
    parse_xml,
)


from pathlib import Path

from honda_accounting.nk_excel_exporter import (
    NkExcelExporter,
)

from pathlib import Path

from honda_accounting.vehicle_mapper import (
    VehicleMapper,
)

from honda_accounting.vehicle_validator import (
    VehicleValidator,
)


from honda_accounting.vehicle_mapper import (
    VehicleMapper,
)

from honda_accounting.vehicle_validator import (
    VehicleValidator,
)

from honda_accounting.nk_builders import (
    NkBuilder,
)



XML_FILE = Path(
    "297031_1_K26THM.xml"
)

PGH_FILE = Path(
    "2611-X-0057454&22016.pdf"
)

CATALOG_FILE = Path(
    "DM Xe.xlsx"
)

print("Honda Motorcycle Import")
print()

print("XML:", XML_FILE)
print("PGH:", PGH_FILE)
print("CATALOG:", CATALOG_FILE)
print(
    "Honda workflow smoke test"
)

print(
    XML_FILE
)
print(
    PGH_FILE
)
print(
    CATALOG_FILE
)

from honda_accounting.motorcycle_catalog import (
    MotorcycleCatalog,
)

catalog = (
    MotorcycleCatalog.load(
        CATALOG_FILE
    )
)

print(
    "Catalog loaded"
)

invoice = parse_xml(
    XML_FILE
)

print(
    "XML parsed"
)

print(invoice)

from honda_accounting.pgh_parser import (
    PGHParser,
)

delivery_sheet = (
    PGHParser()
    .parse(PGH_FILE)
)

print(
    "PGH parsed"
)

print(
    len(
        delivery_sheet.vehicles
    )
)

mapper = VehicleMapper(
    catalog
)

mapping_results = [
    mapper.map_vehicle(
        vehicle
    )
    for vehicle in delivery_sheet.vehicles
]

print(
    "Vehicles mapped"
)

print(
    len(mapping_results)
)

validator = (
    VehicleValidator()
)

report = (
    validator.validate(
        mapping_results,
        invoice,
    )
)



print(
    "Validation complete"
)

print(report)

mapped_vehicles = [
    result.mapped_vehicle
    for result in mapping_results
    if result.mapping_success
]

nk_xm_rows = (
    NkBuilder.build_nk_xm_rows(
        invoice,
        mapped_vehicles,
    )
)

nk_mqc_rows = (
    NkBuilder.build_nk_mqc_rows(
        invoice,
        mapped_vehicles,
    )
)

print(
    "NK XM rows:",
    len(nk_xm_rows),
)

print(
    "NK MQC rows:",
    len(nk_mqc_rows),
)

output_dir = Path(
    "output"
)

output_dir.mkdir(
    exist_ok=True
)

nk_xm_file = (
    output_dir /
    "TEST_NK_XM.xlsx"
)

nk_mqc_file = (
    output_dir /
    "TEST_NK_MQC_XM.xlsx"
)

NkExcelExporter.export_nk_xm(
    nk_xm_rows,
    nk_xm_file,
)

NkExcelExporter.export_nk_mqc(
    nk_mqc_rows,
    nk_mqc_file,
)

print(
    "Excel exported"
)

print(nk_xm_file)
print(nk_mqc_file)

from honda_accounting.nk_builders import (
    NkBuilder,
)

mapped_vehicles = [
    result.mapped_vehicle
    for result in mapping_results
    if result.mapping_success
]

nk_xm_rows = (
    NkBuilder.build_nk_xm_rows(
        invoice,
        mapped_vehicles,
    )
)

nk_mqc_rows = (
    NkBuilder.build_nk_mqc_rows(
        invoice,
        mapped_vehicles,
    )
)

print(
    "NK XM rows:",
    len(nk_xm_rows),
)


print(
    "NK MQC rows:",
    len(nk_mqc_rows),
)

print(
    "Validation complete"
)

print(report)

mapped_vehicles = [
    result.mapped_vehicle
    for result in mapping_results
    if result.mapping_success
]

from honda_accounting.nk_builders import (
    NkBuilder,
)

from honda_accounting.vehicle_validator import (
    VehicleValidator,
)