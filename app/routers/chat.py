from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session, select
from app.database import get_session
from app.models import ChatMessage, Business, User
from app.auth import get_current_user

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/{business_id}/messages", response_model=ChatMessage)
def add_message(business_id: int, message: str, session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):
    b = session.get(Business, business_id)
    if not b:
        raise HTTPException(404, "Business not found")
    # only owner or moderator can add message
    if current_user.role != "moderator" and b.owner_id != current_user.id:
        raise HTTPException(403, "Not allowed")
    chat = ChatMessage(business_id=business_id, sender=current_user.username, message=message)
    session.add(chat)
    session.commit()
    session.refresh(chat)
    return chat

@router.get("/{business_id}/messages", response_model=List[ChatMessage])
def get_messages(business_id: int, session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):
    b = session.get(Business, business_id)
    if not b:
        raise HTTPException(404, "Business not found")
    if current_user.role != "moderator" and b.owner_id != current_user.id:
        raise HTTPException(403, "Not allowed")
    return session.exec(select(ChatMessage).where(ChatMessage.business_id == business_id)).all()
