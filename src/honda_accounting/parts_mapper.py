from honda_accounting.part_converter import (
    PartConverter,
)


class PartsMapper:
    def __init__(
        self,
        catalog,
    ) -> None:
        self.converter = (
            PartConverter(
                catalog
            )
        )

    def map_invoice(
        self,
        invoice,
    ):
        results = []

        for line in (
            invoice.lines
        ):
            converted = (
                self.converter.convert(
                    line.item_code,
                    line.quantity,
                )
            )

            results.append(
                converted
            )

        return results