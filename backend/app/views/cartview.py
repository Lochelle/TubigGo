from fastapi import APIRouter, HTTPException, Depends
from ..base.usercontext import UserContext
from ..utils.jwt_required import jwt_required
from ..base.permission import Role_Permissions
from ..services.cartservice import CartService
from ..base.order import OrderRequest


router = APIRouter()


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
