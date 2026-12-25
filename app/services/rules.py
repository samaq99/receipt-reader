from decimal import Decimal

AMOUNT_NEED_HUMAN_APPROVAL = 5000

def is_human_approval_required(bill_amount: Decimal) -> bool:
    return bill_amount > AMOUNT_NEED_HUMAN_APPROVAL
