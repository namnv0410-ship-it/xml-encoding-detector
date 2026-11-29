from pathlib import Path

import pandas as pd

from honda_accounting.models import (
    PartCatalogItem,
)


class PartCatalog:
    def __init__(
        self,
    ) -> None:
        self._items = {}

    @classmethod
    def load(
        cls,
        excel_file: str | Path,
    ) -> "PartCatalog":
        catalog = cls()

        dataframe = pd.read_excel(
            excel_file,
            engine="openpyxl",
        )

        for _, row in dataframe.iterrows():
            invoice_code = str(
                row["Mã PT HĐ"]
            ).strip()

            if (
                invoice_code == "nan"
            ):
                continue

            item = PartCatalogItem(
                invoice_code=invoice_code,

                misa_code=str(
                    row["Mã chuyển đổi"]
                ).strip(),

                conversion_ratio=float(
                    row[
                        "Tỷ lệ chuyển đổi"
                    ]
                ),

                unit=str(
                    row["ĐVT"]
                ).strip(),

                name=None
                if pd.isna(
                    row["Tên PT"]
                )
                else str(
                    row["Tên PT"]
                ),

                vat_rate=float(
                    row["Thuế suất"]
                ),
            )

            catalog._items[
                invoice_code
            ] = item

        return catalog

    def get(
        self,
        invoice_code: str,
    ) -> PartCatalogItem | None:
        return self._items.get(
            invoice_code
        )