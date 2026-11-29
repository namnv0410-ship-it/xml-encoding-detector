from honda_accounting.misa_models import (
    MisaPurchaseInvoice,
    MisaPurchaseLine,
)


class NKPTGenerator:
    def generate(
        self,
        invoice,
        converted_parts,
    ) -> MisaPurchaseInvoice:
        lines = []

        for source_line, part in zip(
            invoice.lines,
            converted_parts,
        ):
            lines.append(
                MisaPurchaseLine(
                    item_code=
                    part.misa_code,

                    item_name=
                    part.item_name,

                    quantity=
                    part.converted_quantity,

                    unit=
                    part.unit,

                    unit_price=
                    source_line.unit_price,

                    amount=
                    source_line.amount,

                    vat_rate=
                    source_line.vat_rate,
                )
            )

        return MisaPurchaseInvoice(
            invoice_no=
            invoice.header.invoice_no,

            invoice_date=
            str(
                invoice.header
                .invoice_date
            ),

            supplier_tax_code=
            invoice.header
            .supplier_tax_code,

            supplier_name=
            invoice.header
            .supplier_name,

            delivery_note_no=
            invoice.header.delivery_note_no,

            lines=lines,
        )