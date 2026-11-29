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


catalog = (
    PartCatalog.load(
        "DM PT.xlsx"
    )
)

invoice = parse_xml(
    "667737_1_K26TVB.xml"
)

converted_parts = (
    PartsMapper(
        catalog
    ).map_invoice(
        invoice
    )
)

print()

print(
    "CONVERTED PARTS"
)

for item in converted_parts:
    print(item)

misa_invoice = (
    NKPTGenerator()
    .generate(
        invoice,
        converted_parts,
    )
)

print(
    "Invoice:",
    misa_invoice.invoice_no
)

print(
    "Supplier:",
    misa_invoice.supplier_name
)

print(
    misa_invoice.delivery_note_no
)

print(
    "Lines:",
    len(
        misa_invoice.lines
    )
)

for line in (
    misa_invoice.lines[:5]
):
    print(
        line
    )
from honda_accounting.nkpt_export_rows import (
    NKPTRowBuilder,
)

rows = (
    NKPTRowBuilder()
    .build(
        misa_invoice
    )
)

print()

print(
    "EXPORT ROWS"
)

for row in rows:
    print(
        row
    )