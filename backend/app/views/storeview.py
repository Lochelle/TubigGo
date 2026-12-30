from fastapi import APIRouter, HTTPException, Depends
from ..base.store import StoreRequest, JugTypeRequest, StoreWaterTypeRequest
from ..base.usercontext import UserContext, StoreContext
from ..services.storeservice import StoreService
from pymongo.errors import PyMongoError
from ..utils.jwt_required import jwt_required
from ..utils.get_storeid import get_storeid
from ..base.permission import Role_Permissions


router = APIRouter()


@router.post("/register")
def register(
    payload: StoreRequest,
    uctx: UserContext = Depends(jwt_required)
):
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
        storeid = StoreService.create_store(
            userid=uctx.userid,
            payload=payload
            )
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


@router.post("/add/jug")
def add_jug(
    payload: JugTypeRequest,
    uctx: UserContext = Depends(jwt_required),
    storectx: StoreContext = Depends(get_storeid)
):
    try:
        if uctx.role not in Role_Permissions.STATION.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        jug_id = StoreService.add_jug(
            storeid=storectx.storeid,
            payload=payload
        )
        return {
            "message": f"Store {storectx.storeid} "
            f"added jug type {jug_id}."
        }

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while adding "
            f"jug type to store {storectx.storeid}."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.post("/add/water")
def add_water(
    payload: StoreWaterTypeRequest,
    uctx: UserContext = Depends(jwt_required),
    storectx: StoreContext = Depends(get_storeid)
):
    try:
        if uctx.role not in Role_Permissions.STATION.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        water_id = StoreService.add_water(
            storeid=storectx.storeid,
            payload=payload
        )
        return {
            "message": f"Store {storectx.storeid} "
            f"added water type {water_id}."
        }

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail=f"Database error while adding "
            f"jug type to store {storectx.storeid}."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/my")
def get_my_store(
    uctx: UserContext = Depends(jwt_required),
    storectx: StoreContext = Depends(get_storeid)
):
    try:
        if uctx.role not in Role_Permissions.STATION.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        store = StoreService.get_store(uctx.userid)
        return store

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while adding "
            f"jug type to store {storectx.storeid}."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/get-stores")
def get_stores(
    uctx: UserContext = Depends(jwt_required)
):
    try:
        stores = StoreService.get_stores()
        return stores

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while "
            "fetching all stores."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )
