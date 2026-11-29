from honda_accounting.catalog_loader import (
    PartCatalog,
)

from honda_accounting.parts_mapper import (
    PartsMapper,
)

from honda_accounting.xml_parser import (
    parse_xml,
)

from honda_accounting.nkpt_generator import (
    NKPTGenerator,
)

from honda_accounting.excel_exporter import (
    ExcelExporter,
)

catalog = (
    PartCatalog.load(
        "DM PT.xlsx"
    )
)

invoice = parse_xml(
    r"667737_1_K26TVB.xml"
)

converted_parts = (
    PartsMapper(
        catalog
    ).map_invoice(
        invoice
    )
)

misa_invoice = (
    NKPTGenerator()
    .generate(
        invoice,
        converted_parts,
    )
)

ExcelExporter().export_nkpt(
    misa_invoice,
    "NKPT_Output.xlsx",
)

print(
    "Done!"
)