from fastapi import APIRouter, Depends

from schemas.booking import CreateBookingSchemas
from booking.booking import get_booking_orchestrator, BookingOrchestrator

router = APIRouter()

@router.post("/booking")
async def create_booking(data: CreateBookingSchemas, booking: BookingOrchestrator = Depends(get_booking_orchestrator)):
    return await booking.create_booking(data)


@router.get("/get_booking/{user_id}")
async def get_booking(user_id, booking: BookingOrchestrator = Depends(get_booking_orchestrator)):
    return await booking.get_booking(user_id)


