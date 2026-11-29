from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from dependencies import require_admin
from models import User
from schemas import UserOut

router = APIRouter(prefix="/users", tags=["users"], dependencies=[Depends(require_admin)])

@router.get("", response_model=list[UserOut], summary="List users")
@router.post("/{id}/block", response_model=UserOut, summary="Block user")
@router.post("/{id}/unblock", response_model=UserOut, summary="Unblock user")