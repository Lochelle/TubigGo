from pydantic import (
    BaseModel,
    Field
)
from .order import BaseOrderItem
from ..utils.pydantic_objectid import PyObjectId
from typing import Optional, List


class Cartitem(BaseOrderItem):
    pass


class BaseCart(BaseModel):
    store_id: PyObjectId
    items: List[Cartitem] = Field(default_factory=list, min_length=1)
    owned_by: Optional[PyObjectId] = None


class Cart(BaseCart):
    pass
