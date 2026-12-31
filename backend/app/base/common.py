import pytz
from datetime import datetime as DT


PH_TZ = pytz.timezone("Asia/Manila")
VAT = 0.12
CART_TTL = 300


class TimeRange():
    @classmethod
    def utc_to_manila(cls, dt: DT):
        if dt.tzinfo is None:
            dt = pytz.UTC.localize(dt)
        return dt.astimezone(PH_TZ)

    @classmethod
    def utc_to_manila_iso(cls, dt: DT) -> str:
        return cls.utc_to_manila(dt).isoformat()
