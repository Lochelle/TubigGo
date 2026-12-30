from pymongo import MongoClient
from ..base.settings import settings
from upstash_redis import Redis


DEV_MONGO_URI = settings.DEV_MONGO_URI
DB = settings.DB_NAME

cluster = MongoClient(DEV_MONGO_URI)
db = cluster[DB]
user = db['user']
store = db['store']
water_type = db["water_type"]
jug_type = db["jug_type"]
order = db["order"]


# redis
rds = Redis(
    url=settings.UPSTASH_REDIS_REST_URL,
    token=settings.UPSTASH_REDIS_REST_TOKEN
)
