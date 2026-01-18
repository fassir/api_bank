import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_signup(client: AsyncClient):
    payload = {
        "email": "test@example.com",
        "password": "testpassword",
        "full_name": "Test User"
    }
    response = await client.post("/api/v1/auth/signup", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == payload["email"]
    assert "id" in data

@pytest.mark.asyncio
async def test_signup_existing_email(client: AsyncClient):
    payload = {
        "email": "duplicate@example.com",
        "password": "testpassword",
        "full_name": "Test User"
    }
    await client.post("/api/v1/auth/signup", json=payload)
    # Try again
    response = await client.post("/api/v1/auth/signup", json=payload)
    assert response.status_code == 400

@pytest.mark.asyncio
async def test_login(client: AsyncClient):
    # Setup user
    payload = {
        "email": "login@example.com",
        "password": "testpassword",
        "full_name": "Login User"
    }
    await client.post("/api/v1/auth/signup", json=payload)
    
    # Login
    login_data = {
        "username": "login@example.com",
        "password": "testpassword"
    }
    response = await client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
