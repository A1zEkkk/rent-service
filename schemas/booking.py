from typing_extensions import Self
from pydantic import BaseModel, model_validator, computed_field
from core.config import get_settings
from datetime import date
from decimal import Decimal
from utils.math import calculate_cluster_price
from core.ext.transport.validation import ValidationError


class CreateBookingSchemas(BaseModel):

    user_id: int
    name_space: str

    cpu_required_points: int
    cpu_limit_points: int

    start_rent: date
    end_rent: date

    storage: int

    ram_required_mb: int
    ram_limit_mb: int



    @computed_field
    def amount(self)-> Decimal:
        return calculate_cluster_price(self.cpu_limit_points, self.ram_limit_mb, self.storage, self.end_rent)

    @model_validator(mode="after")
    def validate_data(self):
        if (
            self.cpu_limit_points < self.cpu_required_points
            or self.ram_limit_mb < self.ram_required_mb
            or self.storage < 1000
            or self.end_rent < self.start_rent
        ):
            raise ValidationError("Invalid booking parameters")

        return self



class BookingSchemas(BaseModel):
    user_id: int



class ResponseBookingSchema(BaseModel):
    name_space: str
    start_rent: date
    end_rent: date
    cpu_limit_points: int
    storage: int
    ram_limit_mb: int