from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import or_

from fastapi import HTTPException, status

from app.models.booking import Booking
from app.models.room import Room
from app.schemas.booking import BookingCreate, BookingUpdate

def create_booking(
    booking: BookingCreate,
    current_user,
    db: Session
):

    room = db.query(Room).filter(
        Room.id == booking.room_id,
        Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room not found."
        )

    if booking.start_time >= booking.end_time:
        raise HTTPException(
            status_code=400,
            detail="End time must be greater than start time."
        )

    overlapping = db.query(Booking).filter(
        Booking.room_id == booking.room_id,
        Booking.booking_date == booking.booking_date,
        Booking.status != "Cancelled",
        Booking.start_time < booking.end_time,
        Booking.end_time > booking.start_time
    ).first()

    if overlapping:
        raise HTTPException(
            status_code=400,
            detail="Room is already booked for this time slot."
        )

    new_booking = Booking(
        room_id=booking.room_id,
        employee_id=current_user.id,
        meeting_title=booking.meeting_title,
        booking_date=booking.booking_date,
        start_time=booking.start_time,
        end_time=booking.end_time,
        status="Scheduled"
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)


    return {
        "message": "Booking created successfully.",
        "booking": new_booking
    }

def get_bookings(
    current_user,
    db: Session
):

    if current_user.role == "Admin":
        return db.query(Booking).all()

    return db.query(Booking).filter(
        Booking.employee_id == current_user.id
    ).all()

def get_booking_by_id(
    booking_id: int,
    current_user,
    db: Session
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found."
        )

    if current_user.role == "Employee":
        if booking.employee_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Access denied."
            )

    return booking

def update_booking(
    booking_id: int,
    booking: BookingUpdate,
    current_user,
    db: Session
):

    db_booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not db_booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found."
        )

    if current_user.role == "Employee":
        if db_booking.employee_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="You cannot update another employee's booking."
            )

    if booking.start_time and booking.end_time:
        if booking.start_time >= booking.end_time:
            raise HTTPException(
                status_code=400,
                detail="Invalid booking time."
            )

    if booking.meeting_title is not None:
        db_booking.meeting_title = booking.meeting_title

    if booking.booking_date is not None:
        db_booking.booking_date = booking.booking_date

    if booking.start_time is not None:
        db_booking.start_time = booking.start_time

    if booking.end_time is not None:
        db_booking.end_time = booking.end_time

    if booking.status is not None:
        db_booking.status = booking.status

    db.commit()
    db.refresh(db_booking)

    return {
        "message": "Booking updated successfully.",
        "booking": db_booking
    }

def cancel_booking(
    booking_id: int,
    current_user,
    db: Session
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found."
        )

    if current_user.role == "Employee":
        if booking.employee_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Access denied."
            )

    booking.status = "Cancelled"

    db.commit()

    return {
        "message": "Booking cancelled successfully."
    }

def search_booking(
    title: str,
    db: Session
):

    return db.query(Booking).filter(
        Booking.meeting_title.ilike(f"%{title}%")
    ).all()

def filter_by_date(
    booking_date,
    db: Session
):

    return db.query(Booking).filter(
        Booking.booking_date == booking_date
    ).all()

def filter_by_room(
    room_id: int,
    db: Session
):

    return db.query(Booking).filter(
        Booking.room_id == room_id
    ).all()

def booking_pagination(
    page: int,
    limit: int,
    db: Session
):

    offset = (page - 1) * limit

    bookings = db.query(Booking).offset(offset).limit(limit).all()

    return bookings