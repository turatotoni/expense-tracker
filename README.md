![CI](https://github.com/turatotoni/expense-tracker/actions/workflows/ci.yml/badge.svg)
# Expense Tracker API

Backend sustav za praćenje osobnih troškova, izgrađen u Pythonu (FastAPI) s PostgreSQL bazom.
Projekt je nastao kao praktični način učenja modernog backend razvoja, od osnova do deploya.

## Što sustav radi

- Registracija i prijava korisnika (JWT autentikacija)
- CRUD nad troškovima i kategorijama
- Mjesečni izvještaji po kategorijama
- Pretvorba valuta putem vanjskog API-ja
- Caching izvještaja (Redis)
- Automatski mjesečni sažetak (background task)

## Tech stack

| Područje | Tehnologija |
|---|---|
| Jezik | Python 3.12 |
| Framework | FastAPI, Pydantic |
| Baza | PostgreSQL, SQLAlchemy, Alembic |
| Cache | Redis |
| Testiranje | pytest |
| DevOps | Docker, docker-compose, GitHub Actions |
| Deploy | [Render / Fly.io / AWS] |

## Konfiguracija

```bash
alembic upgrade head
fastapi dev app/main.py
```

## Pokretanje (lokalno)

```bash
git clone https://github.com/TVOJ_USERNAME/expense-tracker-api.git
cd expense-tracker-api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev app/main.py
```

Upute za pokretanje aplikacije bit će dodane s prvim endpointima.

## Struktura projekta

- `app/routers/` HTTP endpointi
- `app/services/` poslovna logika
- `app/repositories/` pristup bazi
- `app/models/` SQLAlchemy modeli
- `app/schemas/` Pydantic sheme
- `tests/` automatizirani testovi
- `sql/` shema baze i izvještajni upiti
- `app/routers/` HTTP endpointi (tanki, samo HTTP)
- `app/services/` poslovna pravila
- `app/repositories/` upiti na bazu

## Testiranje

Treba zasebna baza `expense_tracker_test` i `TEST_DATABASE_URL` u `.env`.

```bash
pytest -v
pytest --cov=app --cov-report=term-missing
```

## Razvoj

```bash
pip install -r requirements-dev.txt
pre-commit install
```

Prije commita automatski se pokreće ruff. CI na svaki push pokreće lint, testove i gradi Docker image.

## Shema baze

![ER dijagram](docs/e-diagram.png)

## Autor

[Tonino Turato]
