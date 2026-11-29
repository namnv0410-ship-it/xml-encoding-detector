from honda_accounting.invoice_parser import (
    HondaInvoiceParser,
)

invoice = (
    HondaInvoiceParser()
    .parse(
        "invoice.xml"
    )
)

print(
    invoice
)