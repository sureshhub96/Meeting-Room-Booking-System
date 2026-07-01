from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.room import Room
from app.schemas.room import RoomCreate, RoomUpdate


def create_room(room: RoomCreate, db: Session):
    """
    Create a new meeting room.
    """

    existing_room = db.query(Room).filter(
        Room.room_name == room.room_name,
        Room.is_deleted == False
    ).first()

    if existing_room:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Room name already exists."
        )

    new_room = Room(
        room_name=room.room_name,
        capacity=room.capacity,
        floor=room.floor,
        amenities=room.amenities,
        is_available=room.is_available
    )

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return {
        "message": "Room created successfully",
        "room": new_room
    }


def get_rooms(db: Session):
    """
    Get all active rooms.
    """

    rooms = db.query(Room).filter(
        Room.is_deleted == False
    ).all()

    return rooms


def get_room_by_id(room_id: int, db: Session):
    """
    Get a room by ID.
    """

    room = db.query(Room).filter(
        Room.id == room_id,
        Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found."
        )

    return room


def update_room(room_id: int, room: RoomUpdate, db: Session):
    """
    Update room details.
    """

    db_room = db.query(Room).filter(
        Room.id == room_id,
        Room.is_deleted == False
    ).first()

    if not db_room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found."
        )

    if room.room_name:
        duplicate = db.query(Room).filter(
            Room.room_name == room.room_name,
            Room.id != room_id,
            Room.is_deleted == False
        ).first()

        if duplicate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Room name already exists."
            )

        db_room.room_name = room.room_name

    if room.capacity is not None:
        db_room.capacity = room.capacity

    if room.floor is not None:
        db_room.floor = room.floor

    if room.amenities is not None:
        db_room.amenities = room.amenities

    if room.is_available is not None:
        db_room.is_available = room.is_available

    db.commit()
    db.refresh(db_room)

    return {
        "message": "Room updated successfully",
        "room": db_room
    }


def delete_room(room_id: int, db: Session):
    """
    Soft delete a room.
    """

    room = db.query(Room).filter(
        Room.id == room_id,
        Room.is_deleted == False
    ).first()

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found."
        )

    room.is_deleted = True

    db.commit()

    return {
        "message": "Room deleted successfully"
    }