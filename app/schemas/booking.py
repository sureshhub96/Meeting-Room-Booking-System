from datetime import date, time

from pydantic import BaseModel, Field
from typing import Literal


class BookingCreate(BaseModel):
    room_id: int

    meeting_title: str = Field(..., min_length=3, max_length=150)

    booking_date: date

    start_time: time

    end_time: time


class BookingUpdate(BaseModel):
    meeting_title: str | None = None

    booking_date: date | None = None

    start_time: time | None = None

    end_time: time | None = None

    status: Literal[
        "Scheduled",
        "Completed",
        "Cancelled"
    ] | None = None


class BookingResponse(BaseModel):
    id: int

    room_id: int

    employee_id: int

    meeting_title: str

    booking_date: date

    start_time: time

    end_time: time

    status: str

    class Config:
        from_attributes = True