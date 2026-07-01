from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from app.database import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)

    room_name = Column(String(100), nullable=False)

    capacity = Column(Integer, nullable=False)

    floor = Column(Integer, nullable=False)

    amenities = Column(String(255))

    is_available = Column(Boolean, default=True)

    is_deleted = Column(Boolean, default=False)

    bookings = relationship(
        "Booking",
        back_populates="room",
        cascade="all, delete-orphan"
    )