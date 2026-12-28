from datetime import date

import pytest
from fastapi.testclient import TestClient

from app.dependencies import get_receipts_repo
from app.main import app
from app.repositories.receipts import ReceiptRepository


@pytest.fixture
def client():
    repo = ReceiptRepository()
    app.dependency_overrides[get_receipts_repo] = lambda: repo
    yield TestClient(app)
    app.dependency_overrides.clear()


def body(amount: str) -> dict:
    return {"expense_category": "fuel", "receipt_date": str(date.today()), "amount": amount, "shop_name": "PSO"}


def test_big_receipt_goes_to_the_waiting_list(client):
    response = client.post("/receipts", json=body("6000"))

    assert response.status_code == 201
    assert [row["id"] for row in client.get("/receipts/waiting").json()] == [response.json()["id"]]


def test_client_cannot_send_a_status(client):
    response = client.post("/receipts", json=body("6000") | {"status": "approved"})

    assert response.status_code == 422


@pytest.mark.parametrize("action, status", [("approve", "approved"), ("reject", "rejected")])
def test_decision_is_saved(client, action, status):
    receipt_id = client.post("/receipts", json=body("6000")).json()["id"]

    response = client.post(f"/receipts/{receipt_id}/{action}")

    assert response.json() == {"id": receipt_id, "status": status}
    repo = app.dependency_overrides[get_receipts_repo]()
    assert repo.get_receipt(receipt_id)["status"] == status


def test_second_decision_gets_409_and_unknown_id_gets_404(client):
    receipt_id = client.post("/receipts", json=body("6000")).json()["id"]
    client.post(f"/receipts/{receipt_id}/approve")

    assert client.post(f"/receipts/{receipt_id}/reject").status_code == 409
    assert client.post("/receipts/999/approve").status_code == 404
