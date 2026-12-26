from pymongo import MongoClient
from dotenv import load_dotenv
import os
from ..base.settings import settings


DEV_MONGO_URI = settings.DEV_MONGO_URI
DB = settings.DB_NAME

cluster = MongoClient(DEV_MONGO_URI)
db = cluster[DB]
user = db['user']
store = db['store']
water_type = db["water_type"]
jug_type =db["jug_type"]