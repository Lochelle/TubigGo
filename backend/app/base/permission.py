from .user import Role
from enum import Enum


class Permissions(Enum):
    pass


class Role_Permissions(Enum):
    CUSTOMER = frozenset({Role.CUSTOMER, Role.MOD})
    STATION = frozenset({Role.STATION, Role.MOD})
