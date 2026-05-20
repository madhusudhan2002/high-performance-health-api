from fastapi import FastAPI

from src.database.db import engine, Base
from src.database.models import Product
from src.api.routes import router

app = FastAPI(
    title="High Performance Health API"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/")
async def home():
    return {
        "message": "API Running Successfully"
    }