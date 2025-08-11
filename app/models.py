from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, nullable=False, unique=True)
    email: str = Field(index=True, nullable=False, unique=True)
    hashed_password: str
    role: str = Field(default="user")  # "user" or "moderator"
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Business(SQLModel, table=True):
    __tablename__ = "businesses"
    id: Optional[int] = Field(default=None, primary_key=True)
    business_name: str
    website_url: Optional[str] = None
    support_email: Optional[str] = None
    is_active: bool = Field(default=True)
    owner_id: int = Field(foreign_key="users.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChatMessage(SQLModel, table=True):
    __tablename__ = "chat_messages"
    id: Optional[int] = Field(default=None, primary_key=True)
    business_id: int = Field(foreign_key="businesses.id")
    sender: str
    message: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
