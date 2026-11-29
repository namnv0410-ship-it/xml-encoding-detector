from pathlib import Path
import xml.etree.ElementTree as ET


xml_file = Path(
    "297031_1_K26THM.xml"
)

tree = ET.parse(
    xml_file
)

root = tree.getroot()

for elem in root.iter():

    tag = elem.tag

    if "}" in tag:
        tag = tag.split(
            "}"
        )[-1]

    text = (
        elem.text.strip()
        if elem.text
        else ""
    )

    if text:

        if len(text) < 80:

            print(
                tag,
                "=>",
                text,
            )