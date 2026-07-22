from datetime import timedelta

from ..routers.auth import ALGORITHM, SECRET_KEY, authenticate_user, create_access_token, get_db, get_current_user
from ..main import app
from fastapi import HTTPException
from .utils import *
from jose import jwt
import pytest

app.dependency_overrides[get_db] = override_get_db

def test_authenticate_user(test_users):
    db = TestingSessionLocal()

    autenticated_user = authenticate_user(test_users.username, 'test123', db)
    assert autenticated_user is not None
    assert autenticated_user.username == test_users.username

    not_existent_user = authenticate_user("blabla", 'test123', db)
    assert not_existent_user is False

def test_create_access_token():
    username = 'testuser'
    user_id = 1
    role = 'user'
    expires_delta = timedelta(days=1)

    token = create_access_token(username, user_id, role, expires_delta)

    decoded_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={'verify_signature': False})

    assert decoded_token['sub'] == username
    assert decoded_token['role'] == role
    assert decoded_token['id'] == user_id

@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    encode = {'sub': 'testuser', 'id': 1, 'role': 'admin'}
    token = jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    user = await get_current_user(token=token)
    assert user == {'username': 'testuser', 'id': 1, 'user_role': 'admin'}


@pytest.mark.asyncio
async def test_get_current_user_missing_payload():
    encode = {'role': 'user'}
    token = jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    with pytest.raises(HTTPException) as excinfo:
        await get_current_user(token=token)
    
    assert excinfo.value.status_code == 401
    assert excinfo.value.detail == 'Could not validate user.'