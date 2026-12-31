from ..base.cart import (
    Cart,
)
from ..utils.mongo_serializer import convert
from bson import ObjectId
import logging
from .databaseservice import rds
from ..utils.generate_hash_key import generate_key
from redis.exceptions import RedisError
from ..base.order import OrderRequest
import json
from ..base.common import CART_TTL


logger = logging.getLogger(__name__)


class CartService():

    @classmethod
    def create_cart(cls, payload: OrderRequest, userid: str, storeid: str):
        try:
            key = generate_key(
                user_id=ObjectId(userid),
                store_id=ObjectId(storeid)
            )
            cart = Cart(**payload.model_dump(), owned_by=userid)
            rds.set(
                key=key,
                value=json.dumps(convert(cart.model_dump())),
                ex=CART_TTL
            )
            return key

        except RedisError:
            logger.exception(
                f"Something went wrong creating a cart for user {userid} "
                f"to store {storeid}."
            )
            raise

    @classmethod
    def fetch_cart(cls, userid: str, storeid: str):
        try:
            cart = rds.get(generate_key(
                user_id=ObjectId(userid),
                store_id=ObjectId(storeid))
            )
            if cart is None:
                return None
            cart = Cart(**json.loads(cart))
            return convert(cart.model_dump())

        except RedisError:
            logger.exception(
                f"Seomthing went wrong fetching cart orders for user {userid}."
            )
            raise
