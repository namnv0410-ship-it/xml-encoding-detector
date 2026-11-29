from datetime import date
from xml.etree import ElementTree

from honda_accounting.models import (
    Invoice,
    InvoiceHeader,
    InvoiceLine,
)


class XMLParserError(
    Exception,
):
    pass


def _get_text(
    root,
    path,
):
    node = root.find(path)

    if node is None:
        return ""

    return (
        node.text or ""
    ).strip()
def parse_xml(
    xml_file,
) -> Invoice:
    tree = (
        ElementTree.parse(
            xml_file
        )
    )

    root = tree.getroot()
    invoice_no = _get_text(
        root,
        ".//SHDon",
    )

    invoice_date = (
        date.fromisoformat(
            _get_text(
                root,
                ".//NLap",
            )
        )
    )

    supplier_name = _get_text(
        root,
        ".//NBan/Ten",
    )

    supplier_tax_code = (
        _get_text(
            root,
            ".//NBan/MST",
        )
    )
    total_before_tax = (
        float(
            _get_text(
                root,
                ".//TgTCThue",
            )
            or 0
        )
    )

    vat_amount = float(
        _get_text(
            root,
            ".//TgTThue",
        )
        or 0
    )

    total_amount = float(
        _get_text(
            root,
            ".//TgTTTBSo",
        )
        or 0
    )
    header = InvoiceHeader(
        invoice_no=invoice_no,

        invoice_date=invoice_date,

        supplier_name=supplier_name,

        supplier_tax_code=
        supplier_tax_code,
        delivery_note_no=
        (
            root.findtext(
                ".//SPGHang"
            )
            or ""
        ),

        total_before_tax=
        total_before_tax,

        vat_amount=vat_amount,

        total_amount=
        total_amount,
    )

    lines = []

    for item in root.findall(
        ".//HHDVu"
    ):
        vat_text = (
            _get_text(
                item,
                "TSuat",
            )
            .replace(
                "%",
                "",
            )
            .strip()
        )

        vat_rate = float(
            vat_text or 0
        )

        line = InvoiceLine(
            item_code=
            _get_text(
                item,
                "MHHDVu",
            ),

            item_name=
            _get_text(
                item,
                "THHDVu",
            ),

            quantity=float(
                _get_text(
                    item,
                    "SLuong",
                )
                or 0
            ),

            unit_price=float(
                _get_text(
                    item,
                    "DGia",
                )
                or 0
            ),

            amount=float(
                _get_text(
                    item,
                    "ThTien",
                )
                or 0
            ),

            vat_rate=vat_rate,
        )

        lines.append(
            line
        )
       
    return Invoice(
        header=header,
        lines=lines,
    )