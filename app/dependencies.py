from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.jwt import get_current_user
from app.utils.role_checker import (
    admin_required,
    employee_required
)

# Database Dependency
def get_database():
    return Depends(get_db)


# Current Logged-in User
def get_logged_in_user():
    return Depends(get_current_user)


# Admin Dependency
def get_admin():
    return Depends(admin_required)


# Employee Dependency
def get_employee():
    return Depends(employee_required)