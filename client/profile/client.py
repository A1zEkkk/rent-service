from fastapi import Depends
from client.base import HttpClient, get_http_client
from core.config import get_settings
from schemas.client.profile import ProfileUpdateSchema

class ProfileClient:
    def __init__(self, http_client: HttpClient):
        self.http_client = http_client
        self.settings = get_settings()

    async def get_user(self, user_id: int):
        result = await self.http_client.request(
            method="GET",
            url=f"{self.settings.profile_path}/get_user/{user_id}",
        )
        return result

    async def update_balance(self, data: ProfileUpdateSchema):
        result = await self.http_client.request(
           method="PUT",
           url=f"{self.settings.profile_path}/update_balance",
            json=data.model_dump()
        )
        return result


async def get_profile_client(client: HttpClient = Depends(get_http_client)) -> ProfileClient:
    return ProfileClient(client)