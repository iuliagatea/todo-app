from .utils import *
from ..routers.user import get_db
from fastapi import status

app.dependency_overrides[get_db] = override_get_db

def test_return_user_not_logged_in():
    response = client.get("/users/")
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_return_user_logged_in(test_users):
    response = client.get("/users/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["username"] == test_users.username

def test_change_password_success(test_users):
    response = client.put("/users/password", json={"password": "test123", "new_password": "testnew123"})
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_change_password_invalid_current_password(test_users):
    response = client.put("/users/password", json={"password": "test", "new_password": "testnew123"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Error on password change"}

def test_change_phone_number_success(test_users):
    response = client.put("/users/phone_number?phone_number=2222222")
    assert response.status_code == status.HTTP_204_NO_CONTENT