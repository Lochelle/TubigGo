from ..base.store import (
    Store,
    StoreRequest,
    StoreWaterType,
    JugType,
    StoreWaterTypeRequest,
    JugTypeRequest
)
from .databaseservice import store as SC
from .databaseservice import water_type as WT
from .databaseservice import jug_type as JT
from pymongo.collection import Collection
import logging
from pymongo.errors import PyMongoError
from ..utils.mongo_serializer import convert
from bson import ObjectId


logger = logging.getLogger(__name__)


class StoreService():
    db: Collection = SC
    water_db: Collection = WT
    jug_db: Collection = JT

    @classmethod
    def create_store(cls, userid: str, payload: StoreRequest):
        try:
            store = Store(**payload.model_dump(), owned_by=ObjectId(userid))
            store_id = cls.db.insert_one(store.model_dump()).inserted_id
            return store_id
        except PyMongoError:
            logger.exception(
                "Something went wrong creating a store."
                )
            raise

    @classmethod
    def add_water(cls, storeid: str, payload: StoreWaterTypeRequest):
        try:
            water_type = StoreWaterType(
                **payload.model_dump(),
                store_id=ObjectId(storeid)
                )
            water_id = cls.water_db.insert_one(
                water_type.model_dump()
                ).inserted_id
            return water_id
        except PyMongoError:
            logger.exception(
                "Something went wrong adding water type product."
                )
            raise

    @classmethod
    def add_jug(cls, storeid: str, payload: JugTypeRequest):
        try:
            print(storeid)
            jug_type = JugType(
                **payload.model_dump(),
                store_id=ObjectId(storeid)
                )
            jug_id = cls.jug_db.insert_one(
                jug_type.model_dump()
                ).inserted_id
            return jug_id
        except PyMongoError:
            logger.exception(
                "Something went wrong adding jug type product."
                )
            raise

    @classmethod
    def get_store(cls, userid: str):
        try:
            match = {
                "owned_by": ObjectId(userid)
            }
            pipeline = [
                {
                    "$match": match
                },
                {
                    "$lookup": {
                        "from": "water_type",
                        "localField": "_id",
                        "foreignField": "store_id",
                        "pipeline": [
                            {
                                "$match": {
                                    "is_active": True
                                }
                            }
                        ],
                        "as": "waterTypes"
                    }
                },
                {
                    "$lookup": {
                        "from": "jug_type",
                        "localField": "_id",
                        "foreignField": "store_id",
                        "pipeline": [
                            {
                                "$match": {
                                    "is_active": True
                                }
                            }
                        ],
                        "as": "jugTypes"
                    }
                },
                {
                    "$set": {
                        "product": {
                            "waterTypes": "$waterTypes",
                            "jugTypes": "$jugTypes"
                        }
                    }
                },
                {
                    "$unset": [
                        "waterTypes",
                        "jugTypes"
                    ]
                }
            ]
            return convert(next(cls.db.aggregate(pipeline=pipeline), None))
        except PyMongoError:
            logger.exception(
                f"Something went wrong fetching the store for {userid}."
                )
            raise

    @classmethod
    def get_stores(cls):
        try:
            pipeline = [
                {
                    "$lookup": {
                        "from": "water_type",
                        "localField": "_id",
                        "foreignField": "store_id",
                        "pipeline": [
                            {
                                "$match": {
                                    "is_active": True
                                }
                            }
                        ],
                        "as": "waterTypes"
                    }
                },
                {
                    "$lookup": {
                        "from": "jug_type",
                        "localField": "_id",
                        "foreignField": "store_id",
                        "pipeline": [
                            {
                                "$match": {
                                    "is_active": True
                                }
                            }
                        ],
                        "as": "jugTypes"
                    }
                },
                {
                    "$set": {
                        "product": {
                            "waterTypes": "$waterTypes",
                            "jugTypes": "$jugTypes"
                        }
                    }
                },
                {
                    "$unset": [
                        "waterTypes",
                        "jugTypes"
                    ]
                }
            ]
            return convert(list(cls.db.aggregate(pipeline=pipeline)))
        except PyMongoError:
            logger.exception(
                "Something went wrong fetching all stores."
                )
            raise
