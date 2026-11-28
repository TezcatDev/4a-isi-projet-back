import secrets

from fastapi import APIRouter, Depends, status, HTTPException

from dependencies import get_current_user
from schemas import (ChangePasswordIn, LoginIn, RegisterIn, RegisterOut,
                     TokenOut, UserOut)
from database import get_session
from models import User 
from security import create_token, hash_password, verify_password
from utils import user_out
from sqlmodel import Session, select

router = APIRouter(prefix="/auth", tags=["auth"])
me_router = APIRouter(tags=["auth"])

@router.post("/register", response_model=RegisterOut, status_code=status.HTTP_201_CREATED,
             summary="Create an account (password generated, shown once)")
def register(data: RegisterIn, session: Session = Depends(get_session)):
    password = secrets.token_urlsafe(9)
    if session.exec(select(User).where(User.name == data.username)).first():
            raise HTTPException(status.HTTP_409_CONFLICT, "Username already taken")
    user = User(name=data.username, hashed_pw=hash_password(password))
    session.add(user)
    session.commit()
    session.refresh(user)
    return {
        "user": user_out(user),
        "generated_password": password,
    }


@router.post("/login", response_model=TokenOut, summary="Log in and get a token")
def login(data: LoginIn, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.name == data.username)).first()
    if user is None or not verify_password(data.password, user.hashed_pw):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Username/pw unacceptable")
    if user.blocked:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "This account is blocked")
    return {"access_token": create_token(user.id), "token_type": "bearer"}


@router.post("/change-pw", status_code=status.HTTP_204_NO_CONTENT,
             summary="Change the current user's password")
def change_password(data: ChangePasswordIn, user: UserOut = Depends(get_current_user), session: Session = Depends(get_session)):
    if not verify_password(data.old_password, user.hashed_pw):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Wrong current password")
    user.hashed_pw = hash_password(data.new_password)
    session.add(user)
    session.commit()
    return None

@me_router.get("/me", response_model=UserOut, summary="Get the currrent user")
def me(user:User =Depends(get_current_user)):
    return user_out(user)
