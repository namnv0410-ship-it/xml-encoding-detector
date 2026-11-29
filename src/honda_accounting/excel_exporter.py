from openpyxl import Workbook


class ExcelExporter:
    HEADERS = [
        "Hiển thị trên sổ",
        "Hình thức mua hàng",
        "Phương thức thanh toán",
        "Nhận kèm hóa đơn",
        "Ngày hạch toán (*)",
        "Ngày chứng từ (*)",
        "Số phiếu nhập (*)",
        "Số chứng từ thanh toán",
        "Mẫu số HĐ",
        "Ký hiệu HĐ",
        "Số hóa đơn",
        "Ngày hóa đơn",
        "Mã nhà cung cấp",
        "Tên nhà cung cấp",
        "Người giao hàng",
        "Diễn giải",
        "NV mua hàng",
        "Mã hàng (*)",
        "Tên hàng",
        "Kho",
        "Hàng hóa giữ hộ/bán hộ",
        "TK kho (*)",
        "TK công nợ/TK tiền (*)",
        "ĐVT",
        "Số lượng",
        "Đơn giá",
        "Thành tiền",
        "Tỷ lệ CK",
        "Tiền chiết khấu",
        "Phí hàng về kho/Chi phí mua hàng",
        "% thuế GTGT",
        "Tỷ lệ tính thuế (Thuế suất KHAC)",
        "Tiền thuế GTGT",
        "TKĐƯ thuế GTGT",
        "TK thuế GTGT",
        "Nhóm HHDV mua vào",
        "Phí trước hải quan",
        "Giá tính thuế NK",
        "% thuế NK",
        "Tiền thuế NK",
        "TK thuế NK",
        "% thuế TTĐB",
        "Tiền thuế TTĐB",
        "TK thuế TTĐB",
    ]

    def export_nkpt(
        self,
        misa_invoice,
        output_file,
    ):
        workbook = Workbook()

        sheet = workbook.active

        sheet.title = (
            "Chứng từ mua hàng nhập kho"
        )

        self._write_header(
            sheet
        )

        row_index = 2

        for line in (
            misa_invoice.lines
        ):
            vat_amount = (
                line.amount
                * line.vat_rate
                / 100
            )

            description = (
                f"Nhập kho PT Honda, "
                f"số HĐ: "
                f"{misa_invoice.invoice_no}, "
                f"ngày "
                f"{misa_invoice.invoice_date}"
            )

            values = [
                None,               # Hiển thị trên sổ
                None,               # Hình thức mua hàng
                None,               # Phương thức thanh toán
                None,               # Nhận kèm hóa đơn

                misa_invoice.invoice_date,
                misa_invoice.invoice_date,

                misa_invoice.delivery_note_no,

                None,               # Số CT thanh toán

                1,                  # Mẫu số HĐ

                "K26TVB",           # Ký hiệu HĐ

                misa_invoice.invoice_no,

                misa_invoice.invoice_date,

                misa_invoice.supplier_tax_code,

                misa_invoice.supplier_name,

                None,               # Người giao hàng

                description,

                None,               # NV mua hàng

                line.item_code,

                line.item_name,

                "KHO_PHUTUNG_HD",

                None,

                1562,

                331,

                line.unit,

                line.quantity,

                line.unit_price,

                line.amount,

                None,               # Tỷ lệ CK

                None,               # Tiền CK

                None,               # Phí hàng về kho

                line.vat_rate,

                None,               # Thuế suất khác

                vat_amount,

                None,

                1331,

                1,

                None,
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ]

            for col_index, value in enumerate(
                values,
                start=1,
            ):
                sheet.cell(
                    row=row_index,
                    column=col_index,
                    value=value,
                )

            row_index += 1

        workbook.save(
            output_file
        )

    def _write_header(
        self,
        sheet,
    ):
        for col_index, header in enumerate(
            self.HEADERS,
            start=1,
        ):
            sheet.cell(
                row=1,
                column=col_index,
                value=header,
            )