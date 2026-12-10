from decimal import Decimal

from app.dependencies import get_rate_client
from app.exceptions import ExternalServiceError
from app.main import app


class FakeRateClient:
    async def get_rates(self, base, symbols=None):
        return {"USD": Decimal("1.10"), "GBP": Decimal("0.85")}


class FailingRateClient:
    async def get_rates(self, base, symbols=None):
        raise ExternalServiceError("Exchange rate service unavailable")


def test_rates(client, auth_headers):
    app.dependency_overrides[get_rate_client] = lambda: FakeRateClient()

    response = client.get("/rates?base=EUR&symbols=USD,GBP", headers=auth_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["base"] == "EUR"
    assert data["rates"]["USD"] == "1.10"


def test_rates_external_failure_gives_502(client, auth_headers):
    app.dependency_overrides[get_rate_client] = lambda: FailingRateClient()

    response = client.get("/rates", headers=auth_headers)

    assert response.status_code == 502


def test_rates_invalid_base(client, auth_headers):
    response = client.get("/rates?base=euro", headers=auth_headers)

    assert response.status_code == 422


def test_rates_requires_auth(client):
    assert client.get("/rates").status_code == 401
