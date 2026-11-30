from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from dependencies import require_admin
from models import User
from schemas import UserOut
from utils import user_out

router = APIRouter(prefix="/users", tags=["users"], dependencies=[Depends(require_admin)])

@router.get("", response_model=list[UserOut], summary="List users")
def list_users(session: Session = Depends(get_session)):
    return [user_out(u) for u in session.exec(select(User)).all()]

@router.post("/{id}/block", response_model=UserOut, summary="Block user")
def temp(id: int):return None
@router.post("/{id}/unblock", response_model=UserOut, summary="Unblock user")
def temp(id: int):return None