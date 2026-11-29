from honda_accounting.models import (
    PartCatalogItem,
)

from honda_accounting.part_converter import (
    PartConverter,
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
            "08203-M00-04ZT1",

            conversion_ratio=
            24,

            unit=
            "Chai",

            name=
            "Dầu phanh",

            vat_rate=
            8,
        )


def test_convert():
    converter = PartConverter(
        FakeCatalog()
    )

    result = converter.convert(
        "08203-M00-04BOX",
        2,
    )

    assert (
        result.converted_quantity
        == 48
    )