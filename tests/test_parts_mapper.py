from honda_accounting.models import (
    Invoice,
    InvoiceHeader,
    InvoiceLine,
    PartCatalogItem,
)

from honda_accounting.parts_mapper import (
    PartsMapper,
)


class FakeCatalog:
    def get(
        self,
        invoice_code,
    ):
        return PartCatalogItem(
            invoice_code=
            invoice_code,

            misa_code=
            invoice_code,

            conversion_ratio=
            1,

            unit=
            "Cái",

            name=
            "Test",

            vat_rate=
            8,
        )


def test_parts_mapper():
    invoice = Invoice(
        header=None,
        lines=[
            InvoiceLine(
                item_code=
                "19105-K0R-V00",

                item_name=
                "TEST",

                quantity=2,

                unit_price=10,

                amount=20,

                vat_rate=8,
            )
        ],
    )

    mapper = PartsMapper(
        FakeCatalog()
    )

    result = (
        mapper.map_invoice(
            invoice
        )
    )

    assert (
        len(result)
        == 1
    )