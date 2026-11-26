from dataclasses import dataclass, field

from marshmallow.validate import Length

from .base import SuccessResponse, BaseDataclass


@dataclass
class MobileQuickNavItem(BaseDataclass):
    id: int = field(metadata={"strict": True})
    name: str = field(metadata={"validate": Length(max=100, min=1)})
    position: int = field(metadata={"strict": True})
    link: str = field(metadata={"validate": Length(max=250)})
    enabled: bool = field()
    name_en: str | None = field(
        default=None, metadata={"validate": Length(max=100)}
    )
    link_en: str | None = field(
        default=None, metadata={"validate": Length(max=250)}
    )


@dataclass
class MobileQuickNavResponse(SuccessResponse):
    result: list[MobileQuickNavItem] = field(
        default_factory=list, metadata={"required": True}
    )


@dataclass
class MobileQuickNavQuerystring(BaseDataclass):
    only_enabled: bool | None = field()
