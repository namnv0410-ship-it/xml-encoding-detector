from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(slots=True)
class MotorcycleCatalogItem:

    mtoc: str

    vehicle_code: str

    vehicle_name: str

    item_code: str

    paint_color: str

    purchase_price: float

    vat_percent: float

    vat_amount: float


class MotorcycleCatalog:

    def __init__(self):
        self._items = {}

    @classmethod
    def load(
        cls,
        excel_file,
    ):
        catalog = cls()

        df = pd.read_excel(
            excel_file,
            engine="openpyxl",
        )

        for _, row in df.iterrows():

            mtoc = str(
                row.get(
                    "MTOC",
                    "",
                )
            ).strip().upper()

            if (
                not mtoc
                or mtoc == "NAN"
            ):
                continue

            vehicle_code = str(
                row.get(
                    "Mã xe",
                    "",
                )
            ).strip()

            vehicle_name = str(
                row.get(
                    "Tên xe",
                    "",
                )
            ).strip()

            item_code = str(
                row.get(
                    "Mã hàng",
                    "",
                )
            ).strip()

            paint_color = str(
                row.get(
                    "Màu sơn",
                    "",
                )
            ).strip()

            purchase_price = float(
                row.get(
                    "Giá nhập",
                    0,
                )
                or 0
            )

            vat_percent = float(
                row.get(
                    "% VAT",
                    0,
                )
                or 0
            )

            vat_amount = float(
                row.get(
                    "VAT",
                    0,
                )
                or 0
            )

            catalog._items[
                mtoc
            ] = MotorcycleCatalogItem(
                mtoc=mtoc,

                vehicle_code=
                vehicle_code,

                vehicle_name=
                vehicle_name,

                item_code=
                item_code,

                paint_color=
                paint_color,

                purchase_price=
                purchase_price,

                vat_percent=
                vat_percent,

                vat_amount=
                vat_amount,
            )

        return catalog

    def get(
        self,
        mtoc,
    ):
        if not mtoc:
            return None

        return self._items.get(
            mtoc.upper()
        )

    def contains(
        self,
        mtoc,
    ):
        return (
            self.get(
                mtoc
            )
            is not None
        )

    @property
    def count(
        self,
    ):
        return len(
            self._items
        )