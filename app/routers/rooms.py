from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.room import RoomCreate
from app.schemas.room import RoomUpdate

from app.services.room_service import (
    create_room,
    get_rooms,
    get_room_by_id,
    update_room,
    delete_room
)

from app.utils.jwt import get_current_user
from app.utils.role_checker import admin_required

router = APIRouter(
    prefix="/rooms",
    tags=["Meeting Rooms"]
)


@router.post("/")
def add_room(
    room: RoomCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return create_room(room, db)


@router.get("/")
def all_rooms(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_rooms(db)


@router.get("/{room_id}")
def room_details(
    room_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_room_by_id(room_id, db)


@router.put("/{room_id}")
def edit_room(
    room_id: int,
    room: RoomUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return update_room(room_id, room, db)


@router.delete("/{room_id}")
def remove_room(
    room_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return delete_room(room_id, db)