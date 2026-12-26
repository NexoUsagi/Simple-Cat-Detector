from fastapi.testclient import TestClient
from myApp.app.main import app

declarated_client = TestClient(app)

def test_make_account():
    response = declarated_client.post(
        "/sign-up",
        json={
            "username": "clara",
            "nickname": "coconut",
            "password": "12345",
            "email": "clara@gmail.com",
            "bio": "Coconut lover here!"
        }
    )

    assert response.status_code == 201

def test_success_login():
    response = declarated_client.post(
        "/log-in",
        json={
            "username": "clara",
            "password": "12345"
        }
    )

    assert response.status_code == 200

def test_wrong_password_login():
    response = declarated_client.post(
        "/log-in",
        json={
            "username": "clara",
            "password": "54321"
        }
    )

    assert response.status_code == 401

def test_wrong_username_login():
    response = declarated_client.post(
        "/log-in",
        json={
            "username": "diana",
            "password": "12345"
        }
    )

    assert response.status_code == 401

def test_get_profile():
    response = declarated_client.get(
        "/get-users"
    )

    response.status_code == 200