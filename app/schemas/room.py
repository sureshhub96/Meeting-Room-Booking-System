from pydantic import BaseModel, Field


class RoomCreate(BaseModel):
    room_name: str = Field(..., min_length=2, max_length=100)

    capacity: int = Field(..., gt=0)

    floor: int = Field(..., ge=0)

    amenities: str

    is_available: bool = True


class RoomUpdate(BaseModel):
    room_name: str | None = None

    capacity: int | None = None

    floor: int | None = None

    amenities: str | None = None

    is_available: bool | None = None


class RoomResponse(BaseModel):
    id: int

    room_name: str

    capacity: int

    floor: int

    amenities: str

    is_available: bool

    class Config:
        from_attributes = True