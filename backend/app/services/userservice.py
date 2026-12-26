from ..base.user import User, CreateUserRequest, LoginRequest
from datetime import datetime as DT
from ..base.common import PH_TZ
from .databaseservice import user as UC
from pymongo.collection import Collection
import logging
from pymongo.errors import PyMongoError
from ..utils.mongo_serializer import convert
from bson import ObjectId


logger = logging.getLogger(__name__)


class UserService():
    db: Collection = UC

    @classmethod
    def create_user(cls, payload: CreateUserRequest):
        try:
            now = DT.now(PH_TZ).replace(microsecond=0)

            customer = User(
                login=payload.login,
                userInfo=payload.userInfo,
                role=payload.role,
                createdAt=now,
                updatedAt=now
            )

            book_id = cls.db.insert_one(customer.model_dump()).inserted_id
            return book_id

        except PyMongoError:
            logger.exception(
                "Something went wrong creating a user."
                )
            raise

    @classmethod
    def get_user_by_username_and_pass(cls, loginPayload: LoginRequest):
        try:
            user = cls.db.find_one({
                "login.username": loginPayload.username,
                "login.password": loginPayload.password,
                "role": loginPayload.role
            })
            # match = {
            #     "login.username": loginPayload.username,
            #     "login.password": loginPayload.password,
            #     "role": loginPayload.role
            # }

            # pipeline = [
            #     {
            #         "$match": match
            #     },
            #     {
            #         "$lookup": {
            #             "from": "store",
            #             "localField": "_id",
            #             "foreignField": "owned_by",
            #             "pipeline": [
            #                {
            #                    "$project": {
            #                         "_id": 1,
            #                         "store_name": 1
            #                     }
            #                 }
            #             ],
            #             "as": "store"
            #         }
            #     },
            #     {
            #         "$set": {
            #             "store": {
            #                 "$first": "$store"
            #             }
            #         }
            #     }
            # ]

            # result = next(cls.db.aggregate(pipeline=pipeline), None)
            # return convert(result) if result is not None else None
            return convert(user)
        except PyMongoError:
            logger.exception(
                "Something went wrong finding the user "
                f"{loginPayload.username} with password."
            )
            raise

    @classmethod
    def get_user_by_username(cls, username: str):
        try:
            user = cls.db.find_one({"login.username": username})
            # match = {
            #     "login.username": username
            # }
            # pipeline = [
            #     {
            #         "$match": match
            #     },
            #     {
            #         "$lookup": {
            #             "from": "store",
            #             "localField": "_id",
            #             "foreignField": "owned_by",
            #             "pipeline": [
            #                {
            #                    "$project": {
            #                         "_id": 1,
            #                         "store_name": 1
            #                     }
            #                 }
            #             ],
            #             "as": "store"
            #         }
            #     },
            #     {
            #         "$set": {
            #             "store": {
            #                 "$first": "$store"
            #             }
            #         }
            #     }
            # ]

            # result = next(cls.db.aggregate(pipeline=pipeline), None)
            # return convert(result) if result is not None else None
            return user
        except PyMongoError:
            logger.exception(
                f"Something went wrong finding the user {username}."
                )
            raise

    @classmethod
    def get_user_by_userid(cls, userid: str):
        try:
            user = cls.db.find_one({"_id": ObjectId(userid)})
            # match = {
            #     "_id": ObjectId(userid)
            # }
            # pipeline = [
            #     {
            #         "$match": match
            #     },
            #     {
            #         "$lookup": {
            #             "from": "store",
            #             "localField": "_id",
            #             "foreignField": "owned_by",
            #             "pipeline": [
            #                {
            #                    "$project": {
            #                         "_id": 1,
            #                         "store_name": 1
            #                     }
            #                 }
            #             ],
            #             "as": "store"
            #         }
            #     },
            #     {
            #         "$set": {
            #             "store": {
            #                 "$first": "$store"
            #             }
            #         }
            #     }
            # ]

            # result = next(cls.db.aggregate(pipeline=pipeline), None)
            # return convert(result) if result is not None else None
            return convert(user)
        except PyMongoError:
            logger.exception(
                f"Something went wrong finding the user {userid}."
                )
            raise
