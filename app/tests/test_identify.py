import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_create_new_contact():
    response = client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "111"
    })

    data = response.json()

    assert response.status_code == 200
    assert data["contact"]["primaryContactId"] == 1
    assert data["contact"]["emails"] == ["a@gmail.com"]
    assert data["contact"]["phoneNumbers"] == ["111"]
    assert data["contact"]["secondaryContactIds"] == []


def test_same_contact():
    client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "111"
    })

    response = client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "111"
    })

    data = response.json()

    assert data["contact"]["primaryContactId"] == 1
    assert len(data["contact"]["secondaryContactIds"]) == 0


def test_secondary_creation():
    client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "111"
    })

    response = client.post("/identify", json={
        "email": "b@gmail.com",
        "phoneNumber": "111"
    })

    data = response.json()

    assert data["contact"]["primaryContactId"] == 1
    assert "b@gmail.com" in data["contact"]["emails"]
    assert len(data["contact"]["secondaryContactIds"]) == 1


def test_merge_two_primaries():
    client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "111"
    })

    client.post("/identify", json={
        "email": "b@gmail.com",
        "phoneNumber": "222"
    })

    response = client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "222"
    })

    data = response.json()

    assert data["contact"]["primaryContactId"] == 1
    assert set(data["contact"]["emails"]) == {"a@gmail.com", "b@gmail.com"}
    assert set(data["contact"]["phoneNumbers"]) == {"111", "222"}
    assert len(data["contact"]["secondaryContactIds"]) == 1


def test_chain_linking():
    client.post("/identify", json={"email": "a@gmail.com", "phoneNumber": "111"})
    client.post("/identify", json={"email": "b@gmail.com", "phoneNumber": "111"})
    client.post("/identify", json={"email": "b@gmail.com", "phoneNumber": "222"})

    response = client.post("/identify", json={
        "email": "a@gmail.com",
        "phoneNumber": "222"
    })

    data = response.json()

    assert len(data["contact"]["emails"]) == 2
    assert len(data["contact"]["phoneNumbers"]) == 2


# ❌ 6. Invalid Input
def test_invalid_input():
    response = client.post("/identify", json={})

    assert response.status_code == 422