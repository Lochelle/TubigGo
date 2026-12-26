from pydantic import BaseModel, field_validator, Field
from .user import User, Role
from typing import Optional
from .store import Store

class UserContext(BaseModel):
    userid: str
    role: Role

class StoreContext(BaseModel):
    storeid: str