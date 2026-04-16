from fastapi import FastAPI
app = FastAPI()
@app.get("/")
async def root():
    return {"message": "TrustBrigde backend is running"}

from app.routes.transactions import router as transactions_router

app.include_router(transactions_router)