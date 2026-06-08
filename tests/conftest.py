import asyncio
from uuid import uuid4

import pytest
import pytest_asyncio
from asgi_lifespan import LifespanManager
from httpx import ASGITransport, AsyncClient

from app.db.database import SessionLocal
from app.db.models import Wallet
from app.main import app


@pytest.fixture(scope="session")
def event_loop():
    policy = asyncio.get_event_loop_policy()
    loop = policy.new_event_loop()
    asyncio.set_event_loop(loop)
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session")
async def client():
    async with LifespanManager(app) as manager:
        transport = ASGITransport(app=manager.app)
        async with AsyncClient(
            transport=transport,
            base_url="http://test",
        ) as ac:
            yield ac


@pytest_asyncio.fixture(scope="function")
async def test_wallet():
    wallet_id = uuid4()

    async with SessionLocal() as session:
        wallet = Wallet(id=wallet_id, balance=1000)
        session.add(wallet)
        await session.commit()
        await session.refresh(wallet)

    yield wallet

    try:
        async with SessionLocal() as session:
            wallet = await session.get(Wallet, wallet_id)
            if wallet:
                await session.delete(wallet)
                await session.commit()
    except Exception:
        pass
