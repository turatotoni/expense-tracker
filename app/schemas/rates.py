from decimal import Decimal

from pydantic import BaseModel


class RatesResponse(BaseModel):
    base: str
    rates: dict[str, Decimal]
