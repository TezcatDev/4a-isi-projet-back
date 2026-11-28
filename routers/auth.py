import secrets

from fastapi import APIRouter, Depends, status

from dependencies import get_current_user
from schemas import (ChangePasswordIn, LoginIn, RegisterIn, RegisterOut,
                     TokenOut, UserOut)
from database import get_session
from models import User 
from security import create_token, hash_password, verify_password
from utils import user_out
from sqlmodel import Session

router = APIRouter(prefix="/auth", tags=["auth"])
me_router = APIRouter(tags=["auth"])

@router.post("/register", response_model=RegisterOut, status_code=status.HTTP_201_CREATED,
             summary="Create an account (password generated, shown once)")
async def register(data: RegisterIn, session: Session = Depends(get_session)):
    password = secrets.token_urlsafe(9)
    #TODO : A compléter avec la BDD
    tempuser = User(id=1, name=data.username, hashed_pw="test")
    return {
        "user": user_out(tempuser),
        "generated_password": password,
    }


@router.post("/login", response_model=TokenOut, summary="Log in and get a token")
async def login(data: LoginIn, session: Session = Depends(get_session)):
    # TODO : A compléter avec la BDD
    tempuid = 1
    return {"access_token": create_token(tempuid), "token_type": "bearer"}


@router.post("/change-pw", status_code=status.HTTP_204_NO_CONTENT,
             summary="Change the current user's password")
def change_password(data: ChangePasswordIn, user: UserOut = Depends(get_current_user)):
    # TODO : A compléter avec la BDD
    return None

@me_router.get("/me", response_model=UserOut, summary="Get the currrent user")
def me(user:User =Depends(get_current_user)):
    return user_out(user)
