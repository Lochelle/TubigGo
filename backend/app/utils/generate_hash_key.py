import hashlib
from bson import ObjectId


def generate_key(user_id: ObjectId, store_id: ObjectId) -> str:
    raw = f"{user_id}:{store_id}"
    return hashlib.sha256(raw.encode()).hexdigest()
