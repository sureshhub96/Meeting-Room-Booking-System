from pydantic import BaseModel, EmailStr, Field
from typing import Literal


class UserRegister(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)

    email: EmailStr

    password: str = Field(..., min_length=6)

    role: Literal["Admin", "Employee"]


class UserLogin(BaseModel):
    email: EmailStr

    password: str


class Token(BaseModel):
    access_token: str

    token_type: str


class UserResponse(BaseModel):
    id: int

    name: str

    email: EmailStr

    role: str

    is_active: bool

    class Config:
        from_attributes = True