import asyncio

import pytest


@pytest.mark.asyncio
async def test_concurrent_deposit(
    client,
    test_wallet,
):
    async def deposit():
        return await client.post(
            f"/api/v1/wallets/{test_wallet.id}/operation",
            json={
                "operation_type": "DEPOSIT",
                "amount": 1,
            },
        )

    await asyncio.gather(
        *[deposit() for _ in range(100)]
    )

    response = await client.get(
        f"/api/v1/wallets/{test_wallet.id}"
    )

    balance = response.json()["balance"]

    assert balance == 1100
