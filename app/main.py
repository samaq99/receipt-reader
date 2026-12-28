from fastapi import FastAPI

from app.routers import receipts

app = FastAPI(title="receipt-reader")
app.include_router(receipts.router)
