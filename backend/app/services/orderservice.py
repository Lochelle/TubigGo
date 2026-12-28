from ..base.order import (
    Order,
    OrderRequest,
)
from .databaseservice import order as OC
from pymongo.collection import Collection
import logging
from pymongo.errors import PyMongoError
from ..utils.mongo_serializer import convert
from bson import ObjectId


logger = logging.getLogger(__name__)


class OrderService():
    db: Collection = OC

    @classmethod
    def create_order(cls, userid: str, storeid: str, payload: OrderRequest):
        try:
            order = Order(
                **payload.model_dump(),
                store_id=ObjectId(storeid),
                owned_by=ObjectId(userid)
            )
            order_id = cls.db.insert_one(order.model_dump()).inserted_id
            return order_id

        except PyMongoError:
            logger.exception(
                "Something went wrong creating an Order."
            )
            raise

    @classmethod
    def get_orders_by_user(cls, userid: str):
        try:
            orders = list(cls.db.find({"owned_by": ObjectId(userid)}))
            return convert(orders)

        except PyMongoError:
            logger.exception(
                f"Something went wrong fetching orders for user {userid}"
            )
            raise

    @classmethod
    def get_orders_by_store(cls, storeid: str):
        try:
            orders = list(cls.db.find({"store_id": ObjectId(storeid)}))
            return convert(orders)

        except PyMongoError:
            logger.exception(
                f"Something went wrong fetching orders for store {storeid}"
            )
            raise

    @classmethod
    def get_order(cls, orderid: str):
        try:
            order = cls.db.find_one({"_id": ObjectId(orderid)})
            return convert(order)

        except PyMongoError:
            logger.exception(
                f"Something went wrong fetching order {orderid}"
            )
            raise
