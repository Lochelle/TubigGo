from fastapi import APIRouter, HTTPException, Depends
from ..base.usercontext import UserContext
from ..utils.jwt_required import jwt_required
from ..base.permission import Role_Permissions
from ..services.cartservice import CartService
from ..base.order import OrderRequest


router = APIRouter()


@router.get("/")
def get_all_carts(uctx: UserContext = Depends(jwt_required)):
    # RETRIEVE ALL THE CUSTOMER'S CART
    pass


@router.get("/{storeid}")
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


@router.post("/{storeid}")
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


@router.get("/id/{cartkey}")
def get_cart_by_key():
    # RETRIEVE A SPECIFIC CART USING CARTKEY
    pass


@router.post("/{storeid}/items")
def add_cart_item():
    # ADD AN ITEM TO STORE
    pass


@router.patch("/{storeid}/items")
def update_cart():
    # UPDATE AN ITEM TO THE CART
    pass


@router.delete("/{storeid}/items/{water_type_id}/{jug_type_id}")
def delete_item_from_cart():
    # REMOVE AN ITEM FROM THE CART
    pass


@router.delete("/{storeid}")
def delete_cart():
    # CLEAR A SPECIFIC CART
    pass
