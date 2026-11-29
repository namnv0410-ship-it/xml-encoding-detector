from dataclasses import dataclass


@dataclass(slots=True)
class NkXmRow:

    posting_date: str

    document_date: str

    delivery_no: str

    invoice_serial: str

    invoice_no: str

    invoice_date: str

    supplier_tax_code: str

    supplier_name: str

    item_code: str

    item_name: str

    warehouse_code: str

    quantity: int

    unit_price: float

    amount: float

    vat_percent: float

    vat_amount: float


@dataclass(slots=True)
class NkMqcXmRow:

    delivery_no: str

    item_code: str

    warehouse_code: str

    frame_no: str

    engine_no: str

    paint_color: str

    qc_sticker: str

    supplier_tax_code: str

    quantity: int
