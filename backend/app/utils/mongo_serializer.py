from bson import ObjectId
from datetime import datetime
from ..base.common import TimeRange


def convert(value):
    if isinstance(value, ObjectId):
        return str(value)
    elif isinstance(value, datetime):
        return TimeRange.utc_to_manila_iso(value)
    elif isinstance(value, list):
        return [convert(v) for v in value]
    elif isinstance(value, dict):
        return {k: convert(v) for k, v in value.items()}
    return value
