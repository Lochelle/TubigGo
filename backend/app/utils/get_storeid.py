from ..base.usercontext import UserContext
from ..base.usercontext import StoreContext
from .jwt_required import jwt_required
from fastapi import Depends, HTTPException
import logging
from pymongo.errors import PyMongoError
from ..services.storeservice import StoreService


logger = logging.getLogger(__name__)


def get_storeid(uctx: UserContext = Depends(jwt_required)):
    try:
        _store = StoreService.get_store(userid=uctx.userid)
        if _store is None:
            raise HTTPException(
                status_code=404,
                detail="Store has not been created yet."
                )
        storectx = StoreContext(storeid=_store["_id"])
        return storectx
    except PyMongoError:
        raise HTTPException(
            status_code=400,
            detail="Something went wrong in the database "
            "while getting st ore id."
            )
    except Exception as ex:
        raise HTTPException(
            status_code=400,
            detail=f"Something went wrong while getting store id. {ex}"
            )
