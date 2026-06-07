from fastapi import FastAPI

from app.api.wallets import router as wallet_router

app = FastAPI(
    title="Wallet Service",
    version="1.0.0",
)

app.include_router(wallet_router)
