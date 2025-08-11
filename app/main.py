import os
print('DEBUG ENV:', os.environ.get('DATABASE_URL'), os.environ.get('JWT_SECRET'), os.environ.get('JWT_ALGORITHM'), os.environ.get('ACCESS_TOKEN_EXPIRE_MINUTES'))
from app.config import settings
print('DEBUG SETTINGS:', settings.DATABASE_URL, settings.JWT_SECRET, settings.JWT_ALGORITHM, settings.ACCESS_TOKEN_EXPIRE_MINUTES)
import startup
from dotenv import load_dotenv
load_dotenv(".env", override=True)
from fastapi import FastAPI
from app.database import engine
from app.models import SQLModel, User, Business, ChatMessage
from app.routers import auth as auth_router, businesses as businesses_router, chat as chat_router

# create tables
SQLModel.metadata.create_all(engine)
app = FastAPI(title="E-commerce Chatbot API (simple auth)")

app.include_router(auth_router.router)
app.include_router(businesses_router.router)
app.include_router(chat_router.router)
