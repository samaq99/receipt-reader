from pydantic import BaseModel, Field, ConfigDict, field_validator
from datetime import date
from decimal import Decimal
from typing import Literal


class Receipt(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    expense_category: Literal["fuel", "repairing", "purchasing", "services", "others"]
    receipt_date: date
    amount: Decimal = Field(gt=0)
    shop_name: str = Field(min_length=1)


    @field_validator("receipt_date")
    @classmethod
    def date_validator(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Future dates are not accepted")
        return value


class ReceiptOut(BaseModel):
    id: int
    expense_category: str
    receipt_date: date
    amount: Decimal
    shop_name: str
    status: str
