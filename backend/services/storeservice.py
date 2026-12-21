from ..base.store import Store, StoreRequest, StoreWaterTypeRequest, JugTypeRequest
from datetime import datetime as DT
from ..base.common import PH_TZ
from .databaseservice import store as SC
from pymongo.collection import Collection
import logging
from pymongo.errors import PyMongoError
from ..utils.mongo_serializer import convert
from bson import ObjectId

logger = logging.getLogger(__name__)

class UserService():
    db: Collection = SC

    @classmethod
    def create_store(cls, userid: str, payload: StoreRequest):
        try:
            store = Store(**payload.model_dump(), owned_by=ObjectId(userid))
            store_id = cls.db.insert_one(store.model_dump()).inserted_id
            return store_id
        except PyMongoError: 
            logger.exception(f"Something went wrong creating a store.")
            raise

    @classmethod
    def add_product(cls, storeid: str, payload: )