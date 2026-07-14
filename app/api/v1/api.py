from fastapi import APIRouter

from app.modules.example.router import router as example_router
from app.modules.Resources.router import router as resource_router
from app.modules.ChatBot.router import router as chatbot_router


api_router = APIRouter()

api_router.include_router(example_router,prefix="/example",tags=["Example"])
api_router.include_router(resource_router,prefix="/resources",tags=["Resources"])
api_router.include_router(chatbot_router,prefix="/chat",tags=["Chat"])