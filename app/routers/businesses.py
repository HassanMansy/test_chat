from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session, select
from app.database import get_session
from app.models import Business, User
from app.auth import get_current_user, require_moderator

router = APIRouter(prefix="/businesses", tags=["businesses"])

@router.post("/", response_model=Business)
def create_business(b: Business, session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):
    # ensure owner is current user (ignore owner set by client)
    b.owner_id = current_user.id
    session.add(b)
    session.commit()
    session.refresh(b)
    return b

@router.get("/", response_model=List[Business])
def list_businesses(session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):
    if current_user.role == "moderator":
        return session.exec(select(Business)).all()
    return session.exec(select(Business).where(Business.owner_id == current_user.id)).all()

@router.get("/{business_id}", response_model=Business)
def get_business(business_id: int, session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):
    b = session.get(Business, business_id)
    if not b:
        raise HTTPException(404, "Business not found")
    if current_user.role != "moderator" and b.owner_id != current_user.id:
        raise HTTPException(403, "Not allowed")
    return b

@router.put("/{business_id}", response_model=Business)
def update_business(business_id: int, b_update: Business, session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):
    b = session.get(Business, business_id)
    if not b:
        raise HTTPException(404, "Business not found")
    if current_user.role != "moderator" and b.owner_id != current_user.id:
        raise HTTPException(403, "Not allowed")
    # update allowed fields
    for attr, val in b_update.dict(exclude_unset=True).items():
        if attr == "id" or attr == "owner_id":
            continue
        setattr(b, attr, val)
    session.add(b)
    session.commit()
    session.refresh(b)
    return b

@router.delete("/{business_id}", dependencies=[Depends(require_moderator)])
def delete_business(business_id: int, session: Session = Depends(get_session)):
    b = session.get(Business, business_id)
    if not b:
        raise HTTPException(404, "Business not found")
    session.delete(b)
    session.commit()
    return {"detail": "deleted"}
