from dataclasses import (
    dataclass,
)


@dataclass(slots=True)
class MisaPurchaseLine:
    item_code: str

    item_name: str

    quantity: float

    unit: str

    unit_price: float

    amount: float

    vat_rate: float


@dataclass(slots=True)
class MisaPurchaseInvoice:
    invoice_no: str

    invoice_date: str

    supplier_tax_code: str

    supplier_name: str

    delivery_note_no: str

    lines: list[
        MisaPurchaseLine
    ]