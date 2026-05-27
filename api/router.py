from fastapi import APIRouter
from api.routes import auth, loans

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(loans.router, prefix="/loans", tags=["loans"])
