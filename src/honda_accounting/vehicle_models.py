from dataclasses import dataclass


@dataclass(slots=True)
class MappedVehicle:

    mtoc: str

    vehicle_code: str

    vehicle_name: str

    misa_item_code: str
  
    paint_color: str

    frame_no: str

    engine_no: str

    qc_sticker: str

    container_no: str

    purchase_price: float

    vat_percent: float

    vat_amount: float