from honda_accounting.nk_models import (
    NkXmRow,
    NkMqcXmRow,
)


class NkBuilder:

    @staticmethod
    def build_nk_xm_rows(
        invoice,
        vehicles,
    ):

        rows = []

        for vehicle in vehicles:

            rows.append(
                NkXmRow(
                    posting_date=
                    invoice.header.invoice_date,

                    document_date=
                    invoice.header.invoice_date,

                    delivery_no=
                    invoice.header.delivery_note_no,

                    invoice_serial=
                    "",

                    invoice_no=
                    invoice.header.invoice_no,

                    invoice_date=
                    invoice.header.invoice_date,

                    supplier_tax_code=
                    "2500150543",

                    supplier_name=
                    "CÔNG TY HONDA VIỆT NAM",

                    item_code=
                    vehicle.misa_item_code,

                    item_name=
                    vehicle.vehicle_name,

                    warehouse_code=
                    "KHO_XEMAY_HD",

                    quantity=1,

                    unit_price=
                    vehicle.purchase_price,

                    amount=
                    vehicle.purchase_price,

                    vat_percent=
                    vehicle.vat_percent,

                    vat_amount=
                    vehicle.vat_amount,
                )
            )

        return rows

    @staticmethod
    def build_nk_mqc_rows(
        invoice,
        vehicles,
    ):

        rows = []

        for vehicle in vehicles:

            rows.append(
                NkMqcXmRow(
                    delivery_no=
                    invoice.header.delivery_note_no,

                    item_code=
                    vehicle.misa_item_code,

                    warehouse_code=
                    "KHO_XEMAY_HD",

                    frame_no=
                    vehicle.frame_no,

                    engine_no=
                    vehicle.engine_no,

                    paint_color=
                    vehicle.paint_color,

                    qc_sticker=
                    vehicle.qc_sticker,

                    supplier_tax_code=
                    "2500150543",

                    quantity=1,
                )
            )

        return rows