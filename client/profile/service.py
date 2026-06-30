from fastapi import Depends
from .client import ProfileClient, get_profile_client
from schemas.client.profile import ProfileUpdateSchema


class ProfileService:
    def __init__(self, client: ProfileClient):
        self.client = client

    async def get_user(self, user_id: int):
        user = await self.client.get_user(user_id)
        return user

    async def update_balance(self, data: ProfileUpdateSchema):
        await self.client.get_user(data.user_id)
        result = await self.client.update_balance(data)
        return result


async def get_profile_service(client: ProfileClient = Depends(get_profile_client)):
    return ProfileService(client)