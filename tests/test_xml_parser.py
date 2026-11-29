from pathlib import Path

from honda_accounting.xml_parser import (
    parse_xml,
)


def test_parse_xml():
    xml_file = Path(
        "297031_1_K26THM.xml"
    )

    if not xml_file.exists():
        return

    invoice = parse_xml(
        xml_file
    )

    assert (
        invoice.header.invoice_no
        == "297031"
    )