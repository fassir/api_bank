import pytest
from httpx import AsyncClient

# Helper to get token
async def get_token(client: AsyncClient, email: str, password: str) -> str:
    response = await client.post("/api/v1/auth/login", data={"username": email, "password": password})
    return response.json()["access_token"]

@pytest.mark.asyncio
async def test_deposit(client: AsyncClient):
    # Setup user
    payload = {"email": "dep@test.com", "password": "pass", "full_name": "Dep User"}
    await client.post("/api/v1/auth/signup", json=payload)
    token = await get_token(client, "dep@test.com", "pass")
    headers = {"Authorization": f"Bearer {token}"}

    # Deposit
    res = await client.post("/api/v1/transactions/deposit", json={"amount": 100.0, "type": "deposit"}, headers=headers)
    assert res.status_code == 200
    assert res.json()["amount"] == 100.0

@pytest.mark.asyncio
async def test_withdraw_insufficient_funds(client: AsyncClient):
    # Setup user
    payload = {"email": "with@test.com", "password": "pass", "full_name": "With User"}
    await client.post("/api/v1/auth/signup", json=payload)
    token = await get_token(client, "with@test.com", "pass")
    headers = {"Authorization": f"Bearer {token}"}

    # Withdraw 50 (balance 0)
    res = await client.post("/api/v1/transactions/withdraw", json={"amount": 50.0, "type": "withdraw"}, headers=headers)
    assert res.status_code == 400
    assert "Insufficient funds" in res.json()["detail"]

@pytest.mark.asyncio
async def test_transfer(client: AsyncClient):
    # User 1
    await client.post("/api/v1/auth/signup", json={"email": "u1@t.com", "password": "p", "full_name": "U1"})
    token1 = await get_token(client, "u1@t.com", "p")
    headers1 = {"Authorization": f"Bearer {token1}"}
    
    # User 2
    res2 = await client.post("/api/v1/auth/signup", json={"email": "u2@t.com", "password": "p", "full_name": "U2"})
    user2_id = res2.json()["id"]
    # Get User 2 account number (predictable or query?)
    # For now, let's assume predictable based on logic: f"{user.id:08d}"
    user2_acc_num = f"{user2_id:08d}"

    # Deposit to User 1
    await client.post("/api/v1/transactions/deposit", json={"amount": 200.0, "type": "deposit"}, headers=headers1)

    # Transfer U1 -> U2
    res_transfer = await client.post(
        "/api/v1/transactions/transfer", 
        json={"amount": 50.0, "type": "transfer", "to_account_number": user2_acc_num}, 
        headers=headers1
    )
    assert res_transfer.status_code == 200
    
    # Verify U1 Balance (via withdraw check or history)
    # Let's try to withdraw 151 (should fail if balance is 150)
    res_check = await client.post("/api/v1/transactions/withdraw", json={"amount": 151.0, "type": "withdraw"}, headers=headers1)
    assert res_check.status_code == 400

@pytest.mark.asyncio
async def test_validation_negative_amount(client: AsyncClient):
    # Setup user
    await client.post("/api/v1/auth/signup", json={"email": "v@t.com", "password": "p", "full_name": "V"})
    token = await get_token(client, "v@t.com", "p")
    headers = {"Authorization": f"Bearer {token}"}
    
    # Negative amount
    res = await client.post("/api/v1/transactions/deposit", json={"amount": -10.0, "type": "deposit"}, headers=headers)
    assert res.status_code == 422 # Validation error
    
    # Zero amount
    res = await client.post("/api/v1/transactions/deposit", json={"amount": 0.0, "type": "deposit"}, headers=headers)
    assert res.status_code == 422 # Validation error

@pytest.mark.asyncio
async def test_validation_invalid_type(client: AsyncClient):
    # Setup user
    token = await get_token(client, "v@t.com", "p")
    headers = {"Authorization": f"Bearer {token}"}
    
    # String as amount
    res = await client.post("/api/v1/transactions/deposit", json={"amount": "abc", "type": "deposit"}, headers=headers)
    assert res.status_code == 422 # Validation error

