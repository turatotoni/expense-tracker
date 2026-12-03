from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    category_id: int
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    currency: str = Field(default="EUR", min_length=3, max_length=3)
    description: str | None = Field(default=None, max_length=255)
    spent_on: date


class Expense(ExpenseCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int


class ExpenseSummary(BaseModel):
    number_of_expenses: int
    sum_of_expenses: Decimal
