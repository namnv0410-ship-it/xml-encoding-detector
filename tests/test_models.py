from datetime import date

from honda_accounting.models import (
    InvoiceHeader,
)


def test_invoice_header():
    header = InvoiceHeader(
        invoice_no="297031",
        invoice_date=date(
            2026,
            11,
            20,
        ),
        supplier_name="Honda",
        supplier_tax_code="2500012345",
        delivery_note_no=
        "PGH001",
        total_before_tax=100,
        vat_amount=10,
        total_amount=110,
    )

    assert header.invoice_no == "297031"