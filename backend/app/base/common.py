import pytz
from pydantic import BaseModel, field_validator, Field
from datetime import datetime as DT
from datetime import time as T
import pytz
from pytz import UTC

PH_TZ = pytz.timezone("Asia/Manila")

class TimeRange():

    @classmethod
    def utc_to_manila (cls, dt: DT):
        if dt.tzinfo is None:
            dt = pytz.UTC.localize(dt)
        return dt.astimezone(PH_TZ)
    
    @classmethod
    def utc_to_manila_iso(cls, dt: DT) -> str:
        return cls.utc_to_manila(dt).isoformat()