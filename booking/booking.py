from client.profile.service import get_profile_service, ProfileService
from service.booking import get_booking_service, BookingService
from schemas.client.profile import ProfileUpdateSchema
from schemas.booking import CreateBookingSchemas
from fastapi import Depends
from core.rabbit.producer import get_rabbit_producer,RabbitProducer

class BookingOrchestrator:
    def __init__(self, profile_service: ProfileService, booking_service: BookingService, producer: RabbitProducer):
        self.profile_service = profile_service
        self.booking_service = booking_service
        self.producer = producer

    async def create_booking(self, booking: CreateBookingSchemas):
        update_data = ProfileUpdateSchema.model_validate(booking)
        await self.profile_service.update_balance(update_data)
        task = await self.booking_service.create_booking(booking)
        result = await self.producer.publish("reserved_name_space", task)
        return result

    async def get_booking(self, user_id):
        result = await self.booking_service.get_booking(user_id)
        return result


async def get_booking_orchestrator(
        profile: ProfileService = Depends(get_profile_service),
        booking: BookingService = Depends(get_booking_service),
        producer: RabbitProducer = Depends(get_rabbit_producer),
)->BookingOrchestrator:
    return BookingOrchestrator(profile, booking, producer)