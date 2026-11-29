class NKPTRowBuilder:
    def build(
        self,
        misa_invoice,
    ):
        rows = []

        for line in (
            misa_invoice.lines
        ):
            rows.append(
                {
                    "invoice_no":
                    misa_invoice.invoice_no,

                    "invoice_date":
                    misa_invoice.invoice_date,

                    "supplier_tax_code":
                    misa_invoice
                    .supplier_tax_code,

                    "supplier_name":
                    misa_invoice
                    .supplier_name,

                    "item_code":
                    line.item_code,

                    "item_name":
                    line.item_name,

                    "quantity":
                    line.quantity,

                    "unit":
                    line.unit,

                    "unit_price":
                    line.unit_price,

                    "amount":
                    line.amount,

                    "vat_rate":
                    line.vat_rate,
                }
            )

        return rows