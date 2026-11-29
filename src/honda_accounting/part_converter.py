from honda_accounting.models import (
    ConvertedPart,
)


class ConversionError(
    Exception,
):
    pass


class PartConverter:
    def __init__(
        self,
        catalog,
    ) -> None:
        self.catalog = catalog

    def convert(
        self,
        invoice_code: str,
        quantity: float,
    ) -> ConvertedPart:
        item = self.catalog.get(
            invoice_code
        )

        if item is None:
            raise ConversionError(
                (
                    "Missing mapping: "
                    f"{invoice_code}"
                )
            )

        return ConvertedPart(
            invoice_code=invoice_code,

            misa_code=item.misa_code,

            item_name=item.name
            or "",

            quantity=quantity,

            conversion_ratio=
            item.conversion_ratio,

            converted_quantity=
            quantity
            * item.conversion_ratio,

            unit=item.unit,

            vat_rate=item.vat_rate,
        )