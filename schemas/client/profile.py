from pydantic import BaseModel
from decimal import Decimal

class ProfileUpdateSchema(BaseModel):
    #Сделать логику ценообразования на основе данных
    user_id: int
    amount: Decimal