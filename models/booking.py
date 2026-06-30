from .base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, VARCHAR, func, Date, DATE
from datetime import date

import string
import random


def id_generator(size=8):
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(size))



class BookingModel(Base):
    __tablename__ = "booking"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    name_space: Mapped[str] = mapped_column(VARCHAR(30), default=id_generator)

    cpu_required_points: Mapped[int] = mapped_column(Integer, nullable=False)
    cpu_limit_points: Mapped[int] = mapped_column(Integer, nullable=False)

    start_rent: Mapped[date] = mapped_column(DATE, default=date.today())
    end_rent: Mapped[date] = mapped_column(DATE, nullable=False)

    storage: Mapped[int] = mapped_column(Integer, nullable=False)

    ram_required_mb: Mapped[int] = mapped_column(Integer, nullable=False)
    ram_limit_mb: Mapped[int] = mapped_column(Integer, nullable=False)
