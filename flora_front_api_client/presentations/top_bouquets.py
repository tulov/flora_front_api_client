from dataclasses import dataclass, field

from .base import SuccessResponse, BaseDataclass


@dataclass
class TopBouquetItem(BaseDataclass):
    product_id: int = field(metadata={"strict": True})
    position: int = field(metadata={"strict": True})
    order_count: int = field(metadata={"strict": True})


@dataclass
class TopBouquetsResponse(SuccessResponse):
    result: list[TopBouquetItem] = field(
        default_factory=list, metadata={"required": True}
    )


@dataclass
class TopBouquetsQuerystring(BaseDataclass):
    city_id: int = field(metadata={"strict": True})
