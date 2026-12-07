from fastapi import APIRouter

from src.api.endpoints import shift_router, user_router, ai_router

main_router = APIRouter()

main_router.include_router(user_router)
main_router.include_router(shift_router)
main_router.include_router(ai_router)