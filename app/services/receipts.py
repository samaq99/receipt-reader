from app.services.rules import is_human_approval_required


def store_receipt(repo, receipt)->int:
    if is_human_approval_required(receipt.amount):
        status = "waiting"
    else:
        status="saved"
    return repo.save_receipt(receipt, status)
