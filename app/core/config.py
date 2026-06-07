from fastapi import FastAPI

from app.api.wallets import router

app = FastAPI()

app.include_router(router)
