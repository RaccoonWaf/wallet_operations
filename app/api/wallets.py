from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
    )
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import SessionLocal
from app.schemas.wallet import (
    WalletOperation,
    WalletResponse
    )
from app.services.wallet_service import (
    get_wallet_balance,
    perform_operation
    )

router = APIRouter(prefix="/api/v1/wallets", tags=["Wallets"])


async def get_session() -> AsyncSession:
    async with SessionLocal() as session:
        yield session


@router.post(
    "/{wallet_id}/operation",
    status_code=status.HTTP_200_OK,
)
async def wallet_operation(
    wallet_id: UUID,
    data: WalletOperation,
    session: AsyncSession = Depends(get_session),
):
    try:
        wallet = await perform_operation(
            session=session,
            wallet_id=wallet_id,
            operation=data.operation_type,
            amount=data.amount,
        )
        return WalletResponse(
            wallet_id=str(wallet.id),
            balance=wallet.balance,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.get(
    "/{wallet_id}",
    response_model=WalletResponse,
)
async def get_wallet(
    wallet_id: UUID,
    session: AsyncSession = Depends(get_session),
):
    wallet = await get_wallet_balance(
        session=session,
        wallet_id=wallet_id,
    )

    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wallet not found",
        )

    return WalletResponse(
        wallet_id=str(wallet.id),
        balance=wallet.balance,
    )
