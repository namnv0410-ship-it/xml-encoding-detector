from datetime import date

from honda_accounting.models import (
    Invoice,
    InvoiceHeader,
    InvoiceLine,
    ConvertedPart,
)

from honda_accounting.nkpt_generator import (
    NKPTGenerator,
)


def test_generate():
    invoice = Invoice(
        header=InvoiceHeader(
            invoice_no="1",

            invoice_date=
            date.today(),

            supplier_name=
            "Honda",

            supplier_tax_code=
            "123",
            delivery_note_no=
            "PGH001",

            total_before_tax=
            100,

            vat_amount=8,

            total_amount=108,
        ),

        lines=[
            InvoiceLine(
                item_code="A",

                item_name="Test",

                quantity=1,

                unit_price=100,

                amount=100,

                vat_rate=8,
            )
        ],
    )

    converted_parts = [
        ConvertedPart(
            invoice_code="A",

            misa_code="B",

            item_name="Test",

            quantity=1,

            conversion_ratio=1,

            converted_quantity=1,

            unit="Cái",

            vat_rate=8,
        )
    ]

    result = (
        NKPTGenerator()
        .generate(
            invoice,
            converted_parts,
        )
    )

    assert (
        result.lines[0]
        .item_code
        == "B"
    )