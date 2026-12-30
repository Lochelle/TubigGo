from pydantic import (
    BaseModel,
    field_validator,
    Field
)
from enum import Enum
from typing import Optional, List
from datetime import datetime as DT
from .common import PH_TZ
from ..utils.pydantic_objectid import PyObjectId
from .price import Price


class OrderStatus(str, Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    PREPARING = "preparing"
    READY = "ready"
    OUT_FOR_DELIVERY = "out for delivery"
    DELIVERED = "delivered"
    COMPLETED = "completed"
    REJECTED = "rejected"
    CANCELLED = "cancelled"


class BaseOrderItem(BaseModel):
    water_type_id: PyObjectId
    jug_type_id: PyObjectId
    quantity: int = Field(gt=0)


class OrderItem(BaseOrderItem):
    pass


class OrderRequest(BaseModel):
    store_id: PyObjectId
    items: List[OrderItem] = Field(default_factory=list, min_length=1)


class Order(BaseModel):
    store_id: PyObjectId
    items: List[OrderItem] = Field(default_factory=list, min_length=1)
    has_empty_jugs: bool = True
    status: OrderStatus = OrderStatus.PENDING
    owned_by: Optional[PyObjectId] = None
    price: Price
    createdAt: DT

    @field_validator("createdAt", mode="before")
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
