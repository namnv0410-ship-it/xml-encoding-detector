from honda_accounting.vehicle_models import (
    MappedVehicle,
)

from .mapping_result import (
    MappingResult,
)

class VehicleMapper:

    def __init__(
        self,
        catalog,
    ):
        self._catalog = catalog

    def map_vehicle(
        self,
        vehicle,
    ):

        item = (
            self._catalog.get(
                vehicle.mtoc_key
            )
        )

        if item is None:

            return MappingResult(
                vehicle=vehicle,
                catalog_item=None,
                mapped_vehicle=None,
            )

        
        mapped_vehicle = MappedVehicle(
            mtoc=
            item.mtoc,

            vehicle_code=
            item.vehicle_code,

            vehicle_name=
            item.vehicle_name,

            misa_item_code=
            item.item_code,
   
            paint_color=
            item.paint_color,

            frame_no=
            vehicle.frame_no,

            engine_no=
            vehicle.engine_no,

            qc_sticker=
            vehicle.qc_sticker,

            container_no=
            vehicle.container_no,

            purchase_price=
            item.purchase_price,

            vat_percent=
            item.vat_percent,

            vat_amount=
            item.vat_amount,
        )

        return MappingResult(
            vehicle=vehicle,
            catalog_item=item,
            mapped_vehicle=mapped_vehicle,
        )