from decimal import Decimal

import httpx

from app.exceptions import ExternalServiceError


class ExchangeRateClient:
    def __init__(self, base_url: str, timeout: float = 5.0):
        self.base_url = base_url
        self.timeout = timeout

    async def get_rates(self, base: str, symbols: list[str] | None = None) -> dict[str, Decimal]:
        params = {"base": base}
        if symbols:
            params["symbols"] = ",".join(symbols)
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/latest", params=params)
                response.raise_for_status()
        except httpx.HTTPError as exc:
            raise ExternalServiceError("Exchange rate service unavailable") from exc

        rates = response.json()["rates"]
        return {currency: Decimal(str(value)) for currency, value in rates.items()}
