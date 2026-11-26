from typing import Union

from flora_front_api_client.utils.decorators import expectations
from flora_front_api_client.presentations.auth import RenewTokenResponse
from ..presentations.mobile_quick_nav import (
    MobileQuickNavResponse, MobileQuickNavQuerystring,
)
from ..presentations.error import ErrorResponse
from ..schemas import MobileQuickNavResponseSchema
from ..namespaces.base import Namespace


class MobileQuickNavNamespace(Namespace):
    URL = '/mobile-quick-nav-items/'

    @expectations(schema=MobileQuickNavResponseSchema)
    async def all(
        self, query_params: MobileQuickNavQuerystring = None, **kwargs
    ) -> (int, Union[MobileQuickNavResponse, ErrorResponse],
          RenewTokenResponse):
        return await self._get(self.build_url(query_params), **kwargs)
