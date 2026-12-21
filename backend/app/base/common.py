import pytz
from pydantic import BaseModel, field_validator, Field
from datetime import datetime as DT
from datetime import time as T
import pytz
from pytz import UTC

PH_TZ = pytz.timezone("Asia/Manila")