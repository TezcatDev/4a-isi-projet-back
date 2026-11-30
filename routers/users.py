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

def changeBlocked(session: Session, uid: int, blocked: bool, current: User) -> UserOut:
    user = session.get(User, uid)
    if user is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")
    if user.admin or user.id == current.id:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Cannot block an admin account")
    user.blocked = blocked
    session.add(user)
    session.commit()
    session.refresh(user)
    return user_out(user)

@router.post("/{id}/block", response_model=UserOut, summary="Block user")
def block_user(id: int, admin: User = Depends(require_admin),
               session: Session = Depends(get_session)):
    return changeBlocked(session, id, True, admin)

@router.post("/{id}/unblock", response_model=UserOut, summary="Unblock user")
def unblock_user(id: int, admin: User = Depends(require_admin),
                 session: Session = Depends(get_session)):
    return changeBlocked(session, id, False, admin)