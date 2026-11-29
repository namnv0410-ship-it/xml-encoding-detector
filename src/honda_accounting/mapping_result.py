from dataclasses import dataclass

from .vehicle_models import (
    MappedVehicle,
)


@dataclass(slots=True)
class MappingResult:

    vehicle: object

    catalog_item: object | None

    mapped_vehicle: MappedVehicle | None

    @property
    def catalog_found(self) -> bool:
        return self.catalog_item is not None

    @property
    def mapping_success(self) -> bool:
        return self.mapped_vehicle is not None