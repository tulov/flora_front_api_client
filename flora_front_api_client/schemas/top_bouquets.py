import marshmallow_dataclass
from flora_front_api_client.presentations.top_bouquets import (
    TopBouquetsResponse, TopBouquetsQuerystring,
)
from marshmallow import Schema, EXCLUDE

Schema.Meta.unknown = EXCLUDE


TopBouquetsResponseSchema = marshmallow_dataclass.class_schema(
    TopBouquetsResponse
)

TopBouquetsQuerystringSchema = marshmallow_dataclass.class_schema(
    TopBouquetsQuerystring
)
