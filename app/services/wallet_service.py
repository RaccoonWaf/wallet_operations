from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Wallet


async def perform_operation(
    session,
    wallet_id,
    operation,
    amount,
):
    stmt = (
        select(Wallet)
        .where(Wallet.id == wallet_id)
        .with_for_update()
    )

    result = await session.execute(stmt)

    wallet = result.scalar_one_or_none()

    if wallet is None:
        raise ValueError("Wallet not found")

    if operation == "DEPOSIT":
        wallet.balance += amount

    if operation == "WITHDRAW":

        if wallet.balance < amount:
            raise ValueError("Not enough money")

        wallet.balance -= amount

    await session.commit()

    return wallet


async def get_wallet_balance(
    session: AsyncSession,
    wallet_id: UUID,
) -> Wallet | None:
    stmt = (
        select(Wallet)
        .where(Wallet.id == wallet_id)
    )

    result = await session.execute(stmt)

    return result.scalar_one_or_none()
