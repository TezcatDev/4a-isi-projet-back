import secrets

from fastapi import APIRouter, Depends, status

from dependencies import get_current_user
from schemas import (ChangePasswordIn, LoginIn, RegisterIn, RegisterOut,
                     TokenOut, UserOut)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=RegisterOut, status_code=status.HTTP_201_CREATED,
             summary="Create an account (password generated, shown once)")
async def register(data: RegisterIn):
    password = secrets.token_urlsafe(9)
    #TODO : A compléter avec la BDD
    return {
        "user": {"id": 2, "username": data.username, "is_admin": False, "is_blocked": False},
        "generated_password": password,
    }


@router.post("/login", response_model=TokenOut, summary="Log in and get a token")
async def login(data: LoginIn):
    # TODO : A compléter avec la BDD
    return {"access_token": "fake-token", "token_type": "bearer"}


@router.post("/change-pw", status_code=status.HTTP_204_NO_CONTENT,
             summary="Change the current user's password")
async def change_password(data: ChangePasswordIn, user: UserOut = Depends(get_current_user)):
    # TODO : A compléter avec la BDD
    return None
