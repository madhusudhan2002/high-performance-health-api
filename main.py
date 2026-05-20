from fastapi import FastAPI

from src.api.routes import router

app = FastAPI(
    title="High Performance Health API",
    description="""
A production-ready high-performance backend API built using:

- FastAPI
- PostgreSQL
- Redis
- Docker
- Async Processing
- Monitoring
- Kubernetes

Features:
- Product APIs
- Async Processing
- Database Integration
- Performance Optimization
- Scalable Architecture
""",
    version="1.0.0",
    contact={
        "name": "Madhu Sudhan Reddy",
        "email": "madhu@example.com"
    },
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(router)


@app.get(
    "/",
    tags=["Home"]
)
async def home():

    return {
        "message": "API Running Successfully"
    }