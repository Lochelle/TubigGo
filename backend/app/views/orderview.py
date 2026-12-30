from fastapi import APIRouter, HTTPException, Depends
from ..base.order import OrderRequest
from ..base.usercontext import UserContext, StoreContext
from ..services.orderservice import OrderService
from pymongo.errors import PyMongoError
from ..utils.jwt_required import jwt_required
from ..utils.get_storeid import get_storeid
from ..base.permission import Role_Permissions
from ..services.cartservice import CartService


router = APIRouter()


@router.post("/create/{storeid}")
def create_order(
    payload: OrderRequest,
    storeid: str,
    uctx: UserContext = Depends(jwt_required)
):
    try:
        if uctx.role not in Role_Permissions.CUSTOMER.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        orderid = OrderService.create_order(
            usierid=uctx.userid,
            storeid=storeid,
            payload=payload
        )
        return {"message": f"Order {orderid} has been created."}

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while creating an order."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/my-orders")
def get_user_orders(uctx: UserContext = Depends(jwt_required)):
    try:
        if uctx.role not in Role_Permissions.CUSTOMER.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        orders = OrderService.get_orders_by_user(userid=uctx.userid)
        return orders

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail=f"Database error while fetching user {uctx.userid} orders."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/my-store-orders")
def get_store_orders(
    uctx: UserContext = Depends(jwt_required),
    storectx: StoreContext = Depends(get_storeid)
):
    try:
        if uctx.role not in Role_Permissions.CUSTOMER.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        orders = OrderService.get_orders_by_store(storeid=storectx.storeid)
        return orders

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail=f"Database error while fetching "
            f"store {storectx.storeid} orders."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/order/{orderid}")
def get_order(orderid: str, uctx: UserContext = Depends(jwt_required)):
    try:
        order = OrderService.get_order(orderid=orderid)
        return order

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail=f"Database error while fetching order {orderid}"
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/cart/{storeid}")
def get_my_cart(storeid: str, uctx: UserContext = Depends(jwt_required)):
    try:
        cart = CartService.fetch_cart(userid=uctx.userid, storeid=storeid)
        return cart

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.post("/cart/{storeid}/create")
def create_cart(
    storeid: str,
    payload: OrderRequest,
    uctx: UserContext = Depends(jwt_required)
):
    try:
        if uctx.role not in Role_Permissions.CUSTOMER.value:
            raise HTTPException(
                status_code=403,
                detail="You have no permission to access this endpoint."
            )
        cart = CartService.fetch_cart(userid=uctx.userid, storeid=storeid)
        if cart is not None:
            raise HTTPException(
                status_code=400,
                detail="You already have a cart."
            )
        cart_key = CartService.create_cart(
            payload=payload,
            storeid=storeid,
            userid=uctx.userid
        )
        return {"message": f"Order has been added to cart {cart_key}"}

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )
