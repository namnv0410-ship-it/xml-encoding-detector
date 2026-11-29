from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass(slots=True)
class InvoiceHeader:
    invoice_no: str
    invoice_date: date

    supplier_name: str
    supplier_tax_code: str

    delivery_note_no: str

    total_before_tax: float
    vat_amount: float
    total_amount: float


@dataclass(slots=True)
class InvoiceLine:
    item_code: str
    item_name: str

    quantity: float
    unit_price: float
    amount: float

    vat_rate: float


@dataclass(slots=True)
class Invoice:
    header: InvoiceHeader
    lines: list[InvoiceLine]


@dataclass(slots=True)
class PartCatalogItem:
    invoice_code: str

    misa_code: str

    conversion_ratio: float

    unit: str

    name: Optional[str]

    vat_rate: float


@dataclass(slots=True)
class ConvertedPart:
    invoice_code: str

    misa_code: str

    item_name: str

    quantity: float

    conversion_ratio: float

    converted_quantity: float

    unit: str

    vat_rate: float