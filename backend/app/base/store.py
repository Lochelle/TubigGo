from pydantic import BaseModel, field_validator, Field
from enum import Enum
from typing import Optional
from datetime import datetime as DT
from datetime import time as T
import pytz
from pytz import UTC
from .common import PH_TZ
from .user import UserInfo, Login, Role, UserStatus
from ..utils.pydantic_objectid import PyObjectId
from decimal import Decimal

class WaterType(str, Enum):
    PURIFIED = "purified"
    MINERAL = "mineral"
    ALKALINE = "alkaline"

class StoreWaterTypeRequest(BaseModel):
    Water_type: WaterType = WaterType.MINERAL
    price_per_gal: float = Field(gt=0)

    @field_validator('price_per_gal', mode="after")
    def round_float(value):
        if isinstance(value, float):
            return round(value, 2)
        return value

class JugTypeRequest(BaseModel):
    unit_size: int = Field(gt=0)

class StoreWaterType(BaseModel):
    store_id: Optional[PyObjectId] = None
    Water_type: WaterType = WaterType.MINERAL
    price_per_gal: float = Field(gt=0)
    is_active: bool = True

class JugType(BaseModel):
    store_id: Optional[PyObjectId] = None
    unit: str = "gallon"
    unit_size: int = Field(gt=0)
    is_active: bool = True

class StoreRequest(BaseModel):
    store_name: str = Field(..., min_length=3)
    store_description: Optional[str] = None

class Store(BaseModel):
    store_name: str = Field(..., min_length=3)
    store_description: Optional[str] = None
    owned_by: Optional[PyObjectId] = None
    createdAt: DT = Field(default_factory=lambda: DT.now(tz=PH_TZ))
    updatedAt: DT = Field(default_factory=lambda: DT.now(tz=PH_TZ))

    @field_validator("createdAt", "updatedAt", mode="before")
    def normalize_dt(cls, value):
        if isinstance(value, str):
            value = DT.fromisoformat(value)

        if isinstance(value, DT):
            if value.tzinfo is None:
                value = PH_TZ.localize(value)
            else:
                value = value.astimezone(PH_TZ)
            return value
        return value