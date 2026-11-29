from pathlib import Path

import pdfplumber

from honda_accounting.pgh_models import (
    DeliverySheet,
    VehicleRecord,
)


class PGHParser:

    def extract_text(
        self,
        pdf_file,
    ):
        pages = []

        with pdfplumber.open(
            pdf_file
        ) as pdf:

            for page in pdf.pages:

                text = (
                    page.extract_text()
                    or ""
                )

                pages.append(
                    text
                )

        return "\n".join(
            pages
        )

    def parse(
        self,
        pdf_file,
    ):
        return self.parse_table(
            pdf_file
        )

    def parse_table(
        self,
        pdf_file,
    ):
        pdf_file = Path(
            pdf_file
        )

        vehicles = []

        with pdfplumber.open(
            pdf_file
        ) as pdf:

            page = pdf.pages[0]

            tables = (
                page.extract_tables()
            )

        if not tables:

            return DeliverySheet(
                delivery_no="",
                dealer_code="",
                vehicles=[],
            )

        main_table = tables[0]

        delivery_no = ""

        for row in main_table:

            if not row:
                continue

            for cell in row:

                if (
                    cell
                    and "DELIVERY NO"
                    in cell.upper()
                ):
                    parts = cell.split(
                        ":"
                    )

                    if len(parts) > 1:

                        delivery_no = (
                            parts[1]
                            .strip()
                        )

        for row in main_table:

            if not row:
                continue

            mtoc = row[0]

            if (
                not mtoc
                or not mtoc.startswith(
                    "AFB"
                )
            ):
                continue

            model_type = (
                row[1]
                or ""
            )

            color_code = (
                row[4]
                or ""
            )

            qty = int(
                row[5]
                or 0
            )

            frames = (
                row[6]
                or ""
            ).split("\n")

            engines = (
                row[7]
                or ""
            ).split("\n")

            qc_list = (
                row[9]
                or ""
            ).split("\n")

            containers = (
                row[12]
                or ""
            ).split("\n")

            for idx in range(
                qty
            ):

                vehicles.append(
                    VehicleRecord(
                        model=mtoc,

                        model_type=
                        model_type,

                        color=
                        color_code,

                        frame_no=
                        frames[idx].strip()
                        if idx < len(frames)
                        else "",

                        engine_no=
                        engines[idx].strip()
                        if idx < len(engines)
                        else "",

                        qc_sticker=
                        qc_list[idx].strip()
                        if idx < len(qc_list)
                        else "",

                        container_no=
                        containers[idx].strip()
                        if idx < len(containers)
                        else "",
                    )
                )

        return DeliverySheet(
            delivery_no=
            delivery_no,

            dealer_code=
            "",

            vehicles=
            vehicles,
        )