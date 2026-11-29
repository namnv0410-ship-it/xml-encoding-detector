from pathlib import Path
import xml.etree.ElementTree as ET


xml_file = Path(
    "297031_1_K26THM.xml"
)

tree = ET.parse(
    xml_file
)

root = tree.getroot()

interesting = [
    "HDon",
    "DLHDon",
    "TTChung",
    "NBan",
    "NMua",
    "DSHHDVu",
]

for elem in root.iter():

    tag = elem.tag

    if "}" in tag:
        tag = tag.split(
            "}"
        )[-1]

    if any(
        key in tag
        for key in interesting
    ):

        text = (
            elem.text.strip()
            if elem.text
            else ""
        )

        print(
            tag,
            "=>",
            text,
        )