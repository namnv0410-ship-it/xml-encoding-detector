from dataclasses import dataclass


@dataclass(slots=True)
class VehicleRecord:
    """
    Một xe xuất hiện trên phiếu giao hàng.
    """

    model: str

    model_type: str

    color: str

    frame_no: str

    engine_no: str

    qc_sticker: str

    container_no: str

    @property
    def mtoc_key(
        self,
    ) -> str:
        """
        MTOC dùng để tra cứu
        trong DM Xe.xlsx

        MODEL (bỏ dấu cách)
        + TYPE
        + COLOR

        Example
        -------
        MODEL:
            AFB110 K89R

        TYPE:
            V00

        COLOR:
            PB421

        MTOC:
            AFB110K89RV00PB421
        """

        return (
            self.model.replace(
                " ",
                ""
            )
            + self.model_type
            + self.color
        )

    @property
    def frame_model(
        self,
    ) -> str:
        """
        Trích JA393 từ:

        RLHJA3937TY297788
        """

        if len(
            self.frame_no
        ) >= 8:

            return self.frame_no[
                3:8
            ]

        return ""


@dataclass(slots=True)
class DeliverySheet:
    """
    Đại diện cho một
    phiếu giao hàng Honda.
    """

    delivery_no: str

    dealer_code: str

    vehicles: list[
        VehicleRecord
    ]