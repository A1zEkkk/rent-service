from fastapi import Depends

from schemas.booking import CreateBookingSchemas, ResponseBookingSchema, BookingSchemas

from repository.booking import BookingRepository, get_booking_repository

from core.ext.domain.database import AlreadyExistsError, NotFoundError

class BookingService:
    def __init__(self, repository: BookingRepository):
        self.repository = repository

    async def create_booking(self, data: CreateBookingSchemas):
        booking = self.repository.get_booking(data)

        if booking is not None:
            raise AlreadyExistsError(f"Booking already exists in interval: [{data.start_rent}:{data.end_rent}]")

        booking  = await self.repository.create(data)

        result = ResponseBookingSchema.model_validate(booking)

        return result

    async def get_booking(self, user_id):
        booking = self.repository.get_booking(user_id)

        if booking is None:
            raise NotFoundError(f"Not found booking for user_id {user_id}")

        result = ResponseBookingSchema.model_validate(booking)

        return result




async def get_booking_service(booking_repository: BookingRepository = Depends(get_booking_repository))-> BookingService:
    return BookingService(booking_repository)