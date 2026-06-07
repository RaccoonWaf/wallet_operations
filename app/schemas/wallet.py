from enum import Enum

from pydantic import BaseModel


class OperationType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"


class WalletOperation(BaseModel):
    operation_type: OperationType
    amount: int


class WalletResponse(BaseModel):
    wallet_id: str
    balance: int
