from typing import Union

from flora_front_api_client.utils.decorators import expectations
from flora_front_api_client.presentations.auth import RenewTokenResponse
from ..presentations.top_bouquets import (
    TopBouquetsResponse, TopBouquetsQuerystring,
)
from ..presentations.error import ErrorResponse
from ..schemas import TopBouquetsResponseSchema
from ..namespaces.base import Namespace


class TopBouquetsNamespace(Namespace):
    URL = '/top-bouquets/'

    @expectations(schema=TopBouquetsResponseSchema)
    async def all(
        self, query_params: TopBouquetsQuerystring = None, **kwargs
    ) -> (int, Union[TopBouquetsResponse, ErrorResponse],
          RenewTokenResponse):
        return await self._get(self.build_url(query_params), **kwargs)
