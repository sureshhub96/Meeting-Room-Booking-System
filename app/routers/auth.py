from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.auth import UserRegister
from app.schemas.auth import UserLogin

from app.services.auth_service import register_user
from app.services.auth_service import login_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    status_code=201
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    return register_user(user, db)


@router.post(
    "/login"
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    return login_user(user, db)