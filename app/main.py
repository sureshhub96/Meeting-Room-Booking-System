from fastapi import FastAPI

from app.database import Base, engine

# Import models so SQLAlchemy creates tables
from app.models.user import User
from app.models.room import Room
from app.models.booking import Booking

from app.routers.auth import router as auth_router
from app.routers.rooms import router as room_router
from app.routers.bookings import router as booking_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Meeting Room Booking System",
    description="Meeting Room Booking API using FastAPI",
    version="1.0.0"
)

# Register Routers
app.include_router(auth_router)
app.include_router(room_router)
app.include_router(booking_router)


@app.get("/")
def home():
    return {
        "message": "Meeting Room Booking System API is Running"
    }