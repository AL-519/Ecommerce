# schemas/user_schemas.py
from pydantic import BaseModel, EmailStr, model_validator
from typing import Optional


class UserCreateSchema(BaseModel):
    name: str
    email: EmailStr
    phone_number: str
    address: str
    password: str
    confirm_password: str

    @model_validator(mode='after')
    def check_passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError('Passwords do not match')
        return self


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserResponseSchema(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_admin: bool

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
