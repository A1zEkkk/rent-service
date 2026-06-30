from fastapi import Depends

from models.booking import BookingModel

from datetime import date
from sqlalchemy import insert, select
from sqlalchemy.ext.asyncio import AsyncSession

from core.database.db import get_db



class BookingRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data):
        stmt = insert(BookingModel).values(**data.model_dump()).returning(BookingModel)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_booking_by_user_id(self, user_id: int):
        stmt = select(BookingModel).where(BookingModel.user_id == user_id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_booking(self, user_id):
        stmt = select(BookingModel).where(BookingModel.user_id == user_id,
                                          BookingModel.start_rent <= date.today(),
                                          BookingModel.end_rent >= date.today(),
                                          )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()


async def get_booking_repository(db: AsyncSession = Depends(get_db)) -> BookingRepository:
    return BookingRepository(db)