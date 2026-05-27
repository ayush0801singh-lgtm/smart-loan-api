from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from db.database import engine, Base
from api.router import api_router

# Ensure models are imported so Alembic/SQLAlchemy can create tables
from models.user import User
from models.loan import LoanApplication

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Clean up
    await engine.dispose()

app = FastAPI(
    title="Smart Loan Risk Assessment API",
    description="API for processing loan applications and evaluating credit risk.",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Welcome to the Smart Loan Risk Assessment API"}
