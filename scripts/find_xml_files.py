from pathlib import Path

root = Path(".")

for file in root.rglob(
    "*.xml"
):
    print(file)