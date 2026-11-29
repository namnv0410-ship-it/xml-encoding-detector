import pandas as pd


class NkExcelExporter:

    @staticmethod
    def export_nk_xm(
        rows,
        output_file,
    ):

        data = []

        for row in rows:

            data.append(
                {
                    "Hiển thị trên sổ": "",

                    "Hình thức mua hàng":
                    "",

                    "Phương thức thanh toán":
                    "Chuyển khoản",

                    "Nhận kèm hóa đơn":
                    "Có",

                    "Ngày hạch toán (*)":
                    row.posting_date,

                    "Ngày chứng từ (*)":
                    row.document_date,

                    "Số phiếu nhập (*)":
                    row.delivery_no,

                    "Mẫu số HĐ":
                    "1",

                    "Ký hiệu HĐ":
                    row.invoice_serial,

                    "Số hóa đơn":
                    row.invoice_no,

                    "Ngày hóa đơn":
                    row.invoice_date,

                    "Mã nhà cung cấp":
                    "2500150543",

                    "Tên nhà cung cấp":
                    "CÔNG TY HONDA VIỆT NAM",

                    "Diễn giải":
                    (
                        "Nhập xe máy "
                        "Honda"
                    ),

                    "Mã hàng (*)":
                    row.item_code,

                    "Tên hàng":
                    row.item_name,

                    "Kho":
                    row.warehouse_code,

                    "TK kho (*)":
                    "1561",

                    "TK công nợ/TK tiền (*)":
                    "331",

                    "ĐVT":
                    "Chiếc",

                    "Số lượng":
                    row.quantity,

                    "Đơn giá":
                    row.unit_price,

                    "Thành tiền":
                    row.amount,

                    "% thuế GTGT":
                    row.vat_percent,

                    "Tiền thuế GTGT":
                    row.vat_amount,
                }
            )

        df = pd.DataFrame(
            data
        )

        with pd.ExcelWriter(
            output_file,
            engine="openpyxl",
            date_format="DD/MM/YYYY",
            datetime_format="DD/MM/YYYY",
        ) as writer:

            df.to_excel(
                writer,
                index=False,
            )

            ws = writer.book.active

            for column in ["E", "F", "K"]:
                for cell in ws[column][1:]:
                     cell.number_format = "dd/mm/yyyy"
    @staticmethod
    def export_nk_mqc(
        rows,
        output_file,
    ):

        data = []

        for row in rows:

            data.append(
                {
                    "Số phiếu nhập (*)":
                    row.delivery_no,

                    "Mã hàng":
                    row.item_code,

                    "Mã kho":
                    row.warehouse_code,

                    "Mã quy cách 1":
                    row.frame_no,

                    "Mã quy cách 2":
                    row.engine_no,

                    "Mã quy cách 3":
                    row.paint_color,

                    "Mã quy cách 4":
                    row.qc_sticker,

                    "Mã quy cách 5":
                    row.supplier_tax_code,

                    "Số lượng":
                    row.quantity,
                }
            )

        df = pd.DataFrame(
            data
        )

        with pd.ExcelWriter(
            output_file,
            engine="openpyxl",
            date_format="DD/MM/YYYY",
            datetime_format="DD/MM/YYYY",
        ) as writer:

            df.to_excel(
                writer,
                index=False,
            )