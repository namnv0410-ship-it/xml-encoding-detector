from honda_accounting.misa_models import (
    MisaPurchaseInvoice,
    MisaPurchaseLine,
)

from honda_accounting.nkpt_export_rows import (
    NKPTRowBuilder,
)


def test_build_rows():
    invoice = (
        MisaPurchaseInvoice(
            invoice_no="1",

            invoice_date=
            "2026-10-29",

            supplier_tax_code=
            "123",

            supplier_name=
            "Honda",

            delivery_note_no=
            "PGH001",

            lines=[
                MisaPurchaseLine(
                    item_code="A",

                    item_name="B",

                    quantity=1,

                    unit="Cái",

                    unit_price=10,

                    amount=10,

                    vat_rate=8,
                )
            ],
        )
    )

    rows = (
        NKPTRowBuilder()
        .build(invoice)
    )

    assert (
        rows[0]
        ["item_code"]
        == "A"
    )