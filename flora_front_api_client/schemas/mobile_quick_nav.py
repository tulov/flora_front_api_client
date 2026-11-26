import marshmallow_dataclass
from flora_front_api_client.presentations.mobile_quick_nav import (
    MobileQuickNavResponse, MobileQuickNavQuerystring,
)
from marshmallow import Schema, EXCLUDE

Schema.Meta.unknown = EXCLUDE


MobileQuickNavResponseSchema = marshmallow_dataclass.class_schema(
    MobileQuickNavResponse
)

MobileQuickNavQuerystringSchema = marshmallow_dataclass.class_schema(
    MobileQuickNavQuerystring
)
