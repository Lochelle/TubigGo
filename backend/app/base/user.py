from pydantic import BaseModel, field_validator, Field
from enum import Enum
from typing import Optional
from datetime import datetime as DT
from datetime import time as T
import pytz
from pytz import UTC
from .common import PH_TZ

class Role(str, Enum):
    CUSTOMER = "customer"
    STATION = "station"
    MOD = "mod"

class UserStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"

class Login(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=8)

class LoginRequest(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=8)
    role: Role

class UserInfo(BaseModel):
    first_name: str = Field(..., min_length=1)
    middle_name: Optional[str] = None
    last_name: str
    name_extension: Optional[str] = None
    birth_date: Optional[DT] = None
    home_address: str = Field(..., min_length=1)
    phone_number: str = Field(..., min_length=11)
    email: str = Field(..., min_length=1)

    @field_validator("birth_date", mode="before")
    def __bdate_to_mn(cls, value):
        if isinstance(value, str):
            value = DT.fromisoformat(value)

        # Ensure value is datetime
        if isinstance(value, DT):
            if value.tzinfo is None:
                value = PH_TZ.localize(value)
            else:
                value = value.astimezone(PH_TZ)
            return DT.combine(value.date(), T.min, value.tzinfo)
        
        raise ValueError(f"Invalid datetime: {value}")


class CreateUserRequest(BaseModel):
    login: Login
    userInfo: UserInfo
    role: Role = Role.MOD

class User(BaseModel):
    login: Login
    userInfo: UserInfo
    role: Role
    status: UserStatus = UserStatus.ACTIVE
    createdAt: DT   
    updatedAt: DT

    @field_validator("createdAt", "updatedAt", mode="before")
    def normalize_dt(cls, value):
        if isinstance(value, str):
            value = DT.fromisoformat(value)

        if isinstance(value, DT):
            if value.tzinfo is None:
                value = PH_TZ.localize(value)
            else:
                value = value.astimezone(PH_TZ)

            return value.replace(microsecond=0)

        return value
