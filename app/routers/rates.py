from fastapi import APIRouter, Depends, Query

from app.clients.exchange_rates import ExchangeRateClient
from app.dependencies import get_current_user_id, get_rate_client
from app.schemas.rates import RatesResponse

router = APIRouter(prefix="/rates", tags=["rates"])


@router.get("", response_model=RatesResponse)
async def get_rates(
    base: str = Query(default="EUR", pattern=r"^[A-Z]{3}$"),
    symbols: str | None = Query(default=None, pattern=r"^[A-Z]{3}(,[A-Z]{3})*$"),
    client: ExchangeRateClient = Depends(get_rate_client),
    user_id: int = Depends(get_current_user_id),
):
    rates = await client.get_rates(base, symbols.split(",") if symbols else None)
    return RatesResponse(base=base, rates=rates)
