from pydantic import BaseModel
from .user import Role


class UserContext(BaseModel):
    userid: str
    role: Role


class StoreContext(BaseModel):
    storeid: str
