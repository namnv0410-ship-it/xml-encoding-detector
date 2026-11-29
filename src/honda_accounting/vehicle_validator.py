from decimal import Decimal

from .vehicle_models import (
    MappedVehicle,
)

from .validation_models import (
    ValidationReport,
)

class VehicleValidator:

    def validate(
        self,
        mapping_results,
        invoice,
    ) -> ValidationReport:

        report = ValidationReport()

        mapped_vehicles = [
            result.mapped_vehicle
            for result in mapping_results
            if result.mapping_success
        ]


        self._validate_required_fields(
            mapped_vehicles,
            report,
        )

        self._validate_duplicates(
            mapped_vehicles,
            report,
        )

        self._validate_frame_match(
            mapped_vehicles,
            report,
        )

        self._validate_paint_color(
            mapped_vehicles,
            report,
        )

        self._validate_amounts(
            mapped_vehicles,
            invoice,
            report,
        )

        return report

    def _validate_required_fields(
        self,
        mapped_vehicles,
        report: ValidationReport,
    ):

        for vehicle in mapped_vehicles:

            if not vehicle.vehicle_code:

                report.add_error(
                    code="E002",
                    message=(
                        f"MTOC [{vehicle.mtoc}] "
                        f"chưa có Mã xe."
                    ),
                    suggestion=(
                        "Kiểm tra cột "
                        "'Mã xe' trong DM Xe.xlsx."
                    ),
                )

            if not vehicle.misa_item_code:

                report.add_error(
                    code="E003",
                    message=(
                        f"MTOC [{vehicle.mtoc}] "
                        f"chưa có Mã hàng."
                    ),
                    suggestion=(
                        "Kiểm tra cột "
                        "'Mã hàng' trong DM Xe.xlsx."
                    ),
                )

            if vehicle.purchase_price is None:

                report.add_error(
                    code="E004",
                    message=(
                        f"Xe [{vehicle.misa_item_code}] "
                        f"chưa có Giá nhập."
                    ),
                    suggestion=(
                        "Kiểm tra cột "
                        "'Giá nhập' trong DM Xe.xlsx."
                    ),
                )

            if vehicle.vat_percent is None:

                report.add_error(
                    code="E005",
                    message=(
                        f"Xe [{vehicle.misa_item_code}] "
                        f"chưa có % VAT."
                    ),
                    suggestion=(
                        "Kiểm tra cột "
                        "'% VAT' trong DM Xe.xlsx."
                    ),
                )

            if vehicle.vat_amount is None:

                report.add_error(
                    code="E006",
                    message=(
                        f"Xe [{vehicle.misa_item_code}] "
                        f"chưa có Tiền VAT."
                    ),
                    suggestion=(
                        "Kiểm tra cột "
                        "'VAT' trong DM Xe.xlsx."
                    ),
                )

    def _validate_duplicates(
        self,
        mapped_vehicles,
        report: ValidationReport,
    ):

        seen_frames = set()

        for vehicle in mapped_vehicles:

            frame = (
                vehicle.frame_no or ""
            ).strip()

            if not frame:

                report.add_error(
                    code="E007",
                    message=(
                        "Thiếu số khung."
                    ),
                    suggestion=(
                        "Kiểm tra lại PGH."
                    ),
                )

                continue

            if frame in seen_frames:

                report.add_error(
                    code="E009",
                    message=(
                        f"Trùng số khung: "
                        f"{frame}"
                    ),
                    suggestion=(
                        "Kiểm tra lại dữ liệu "
                        "trên PGH."
                    ),
                )

            seen_frames.add(frame)

        seen_engines = set()

        for vehicle in mapped_vehicles:

            engine = (
                vehicle.engine_no or ""
            ).strip()

            if not engine:

                report.add_error(
                    code="E008",
                    message=(
                        "Thiếu số máy."
                    ),
                    suggestion=(
                        "Kiểm tra lại PGH."
                    ),
                )

                continue

            if engine in seen_engines:

                report.add_error(
                    code="E010",
                    message=(
                        f"Trùng số máy: "
                        f"{engine}"
                    ),
                    suggestion=(
                        "Kiểm tra lại dữ liệu "
                        "trên PGH."
                    ),
                )

            seen_engines.add(engine)

    def _validate_frame_match(
        self,
        mapped_vehicles,
        report: ValidationReport,
    ):

        for vehicle in mapped_vehicles:

            frame = (
                vehicle.frame_no or ""
            ).strip()

            if len(frame) < 8:
                continue

            try:

                frame_code = frame[3:8]

                vehicle_code = (
                    vehicle.vehicle_code or ""
                ).strip()

                if (
                    vehicle_code
                    and frame_code != vehicle_code
                ):

                    report.add_error(
                        code="E012",
                        message=(
                            f"Số khung [{frame}] "
                            f"không khớp Mã xe "
                            f"[{vehicle_code}]."
                        ),
                        suggestion=(
                            "Kiểm tra lại "
                            "PGH hoặc DM Xe.xlsx."
                        ),
                    )

            except Exception:

                report.add_error(
                    code="E013",
                    message=(
                        f"Không thể phân tích "
                        f"số khung [{frame}]."
                    ),
                    suggestion=(
                        "Kiểm tra lại định dạng "
                        "số khung."
                    ),
                )

    def _validate_paint_color(
        self,
        mapped_vehicles,
        report: ValidationReport,
    ):

        for vehicle in mapped_vehicles:

            color = (
                str(
                    vehicle.paint_color
                    or ""
                )
                .strip()
                .upper()
            )

            if color in (
                "",
                "#N/A",
                "NAN",
            ):

                report.add_warning(
                    code="W001",
                    message=(
                        f"Xe [{vehicle.misa_item_code}] "
                        f"chưa khai báo "
                        f"màu sơn."
                    ),
                    suggestion=(
                        "Cập nhật cột "
                        "'Màu sơn' trong "
                        "DM Xe.xlsx."
                    ),
                )

    def _validate_amounts(
        self,
        mapped_vehicles,
        invoice,
        report: ValidationReport,
    ):

    
        subtotal = sum(
            (
                vehicle.purchase_price
                or Decimal("0")
            )
            for vehicle in mapped_vehicles
        )

        vat_total = sum(
            (
                vehicle.vat_amount
                or Decimal("0")
            )
            for vehicle in mapped_vehicles
        )

        grand_total = (
            subtotal
            + vat_total
        )

        if (
            subtotal != invoice.header.total_before_tax
            or vat_total != invoice.header.vat_amount
            or grand_total != invoice.header.total_amount
        ):

            report.add_error(
                code="E011",
                message=(
                    "Tổng tiền theo DM Xe "
                    "không khớp XML.\n"
                    f"Subtotal: "
                    f"{subtotal:,} / "
                    f"{invoice.header.total_before_tax:,}\n"
                    f"VAT: "
                    f"{vat_total:,} / "
                    f"{invoice.header.vat_amount:,}\n"
                    f"Grand Total: "
                    f"{grand_total:,} / "
                    f"{invoice.header.total_amount:,}"
                ),
                suggestion=(
                    "Kiểm tra lại Giá nhập, "
                    "VAT và dữ liệu DM Xe.xlsx."
                ),
            )