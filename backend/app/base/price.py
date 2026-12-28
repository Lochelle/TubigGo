from pydantic import (
    BaseModel,
    Field
)
from .common import VAT


class Price(BaseModel):
    sub_total: float = Field(gt=1)
    vat: float = Field(default=VAT, gt=1)
    grand_total: float = Field(gt=1)
