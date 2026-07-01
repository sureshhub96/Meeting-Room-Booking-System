from datetime import date

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.booking import BookingCreate
from app.schemas.booking import BookingUpdate

from app.utils.jwt import get_current_user

from app.services.booking_service import (
    create_booking,
    get_bookings,
    get_booking_by_id,
    update_booking,
    cancel_booking,
    search_booking,
    filter_by_date,
    filter_by_room,
    booking_pagination
)

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

@router.post("/")
def add_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return create_booking(
        booking,
        current_user,
        db
    )

@router.get("/")
def all_bookings(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_bookings(
        current_user,
        db
    )

@router.get("/{booking_id}")
def booking_details(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_booking_by_id(
        booking_id,
        current_user,
        db
    )

@router.put("/{booking_id}")
def edit_booking(
    booking_id: int,
    booking: BookingUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return update_booking(
        booking_id,
        booking,
        current_user,
        db
    )

@router.delete("/{booking_id}")
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return cancel_booking(
        booking_id,
        current_user,
        db
    )

@router.get("/search/")
def search(
    title: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return search_booking(
        title,
        db
    )

@router.get("/filter/date/")
def filter_date(
    booking_date: date,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return filter_by_date(
        booking_date,
        db
    )

@router.get("/filter/room/")
def filter_room(
    room_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return filter_by_room(
        room_id,
        db
    )

@router.get("/page/")
def pagination(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return booking_pagination(
        page,
        limit,
        db
    )