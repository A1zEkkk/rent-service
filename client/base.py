import httpx
from fastapi import Depends
from httpx import AsyncClient
from core.client.client import get_async_client
from core.ext.external.profile import (
    ExternalServiceNotFoundError, ExternalServiceBadRequestError, ExternalSrviceTimeOutError
)


class HttpClient:
    def __init__(self, client: AsyncClient):
        self._client = client

    async def request(self, method: str, url: str, **kwargs):
        try:
            response = await self._client.request(
                method,
                url,
                **kwargs
            )
            response.raise_for_status()
            return response.json()

        except httpx.TimeoutException:
            raise ExternalSrviceTimeOutError

        except httpx.HTTPStatusError as e:
            status_code = e.response.status_code
            if status_code == 404:
                raise ExternalServiceNotFoundError()

            elif status_code == 400:
                raise ExternalServiceBadRequestError()

            raise ExternalServiceBadRequestError(f"status: {status_code}")


async def get_http_client(client: AsyncClient = Depends(get_async_client))->HttpClient:
    return HttpClient(client)
