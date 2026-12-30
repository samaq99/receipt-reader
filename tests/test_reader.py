from datetime import date
from decimal import Decimal

from app.schemas import Receipt
from app.services.reader import read_receipt


class FakeLLM:
    def __init__(self, answer):
        self.answer = answer
        self.prompt = None

    def with_structured_output(self, schema, method):
        return self

    def invoke(self, prompt):
        self.prompt = prompt
        return self.answer


def test_reader_sends_the_message_and_returns_the_receipt():
    answer = Receipt(expense_category="fuel", receipt_date=date(2026, 12, 27),
                     amount=Decimal("6500"), shop_name="PSO")
    llm = FakeLLM(answer)

    result = read_receipt(llm, "PSO 27/12/26 Rs 6,500")

    assert result == answer
    assert "PSO 27/12/26 Rs 6,500" in llm.prompt
