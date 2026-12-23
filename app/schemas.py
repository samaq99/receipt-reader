from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal

class Receipt(BaseModel):
    expense_category: str = Field(min_length=1)
    receipt_date: date
    amount: Decimal = Field(gt=0)
    shop_name: str = Field(min_length=1)
    