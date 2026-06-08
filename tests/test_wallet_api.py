import pytest
from uuid import uuid4


@pytest.mark.asyncio
async def test_get_wallet_balance(
    client,
    test_wallet,
):
    response = await client.get(
        f"/api/v1/wallets/{test_wallet.id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["balance"] == 1000


@pytest.mark.asyncio
async def test_wallet_not_found(client):
    response = await client.get(
        f"/api/v1/wallets/{uuid4()}"
    )

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_deposit(
    client,
    test_wallet,
):
    response = await client.post(
        f"/api/v1/wallets/{test_wallet.id}/operation",
        json={
            "operation_type": "DEPOSIT",
            "amount": 500,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["balance"] == 1500


@pytest.mark.asyncio
async def test_withdraw(
    client,
    test_wallet,
):
    response = await client.post(
        f"/api/v1/wallets/{test_wallet.id}/operation",
        json={
            "operation_type": "WITHDRAW",
            "amount": 300,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["balance"] == 700


@pytest.mark.asyncio
async def test_withdraw_not_enough_money(
    client,
    test_wallet,
):
    response = await client.post(
        f"/api/v1/wallets/{test_wallet.id}/operation",
        json={
            "operation_type": "WITHDRAW",
            "amount": 5000,
        },
    )

    assert response.status_code == 400
