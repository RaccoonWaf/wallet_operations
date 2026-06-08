import uuid

from sqlalchemy import (
    BigInteger,
    UUID
    )
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column
    )


class Base(DeclarativeBase):
    """
    Хранение метаданных всех моделей.
    """
    pass


class Wallet(Base):
    __tablename__ = "wallets"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    balance: Mapped[int] = mapped_column(
        BigInteger,
        default=0,
        nullable=False,
    )
