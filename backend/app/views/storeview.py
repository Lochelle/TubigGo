from fastapi import APIRouter, HTTPException, Response, Cookie, Depends, Body
from typing import Optional
from ..base.store import StoreRequest
from ..base.usercontext import UserContext
from ..services.storeservice import StoreService
from pymongo.errors import PyMongoError
from ..base.settings import settings, SECRET_KEY, ALG
import jwt
from datetime import datetime, timezone, timedelta
from ..utils.jwt_required import jwt_required
from ..base.permission import Role_Permissions

router = APIRouter()
@router.post("/register")
def register(payload: StoreRequest, uctx: UserContext = Depends(jwt_required)):
    try:
        if uctx.role not in Role_Permissions.STATION.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        store = StoreService.get_store(userid=uctx.userid)
        if store:
            raise HTTPException(
                status_code=400,
                detail=f"User {uctx.userid} already have a store."
            )
        storeid = StoreService.create_store(userid=uctx.userid, payload=payload)
        return {"message": f"User {storeid} has been created."}
    
    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while creating store."
        )

    except HTTPException:
        raise 

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )