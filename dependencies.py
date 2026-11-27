from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlmodel import Session
from database import get_session
from security import decode_token
from models import User

bearer = HTTPBearer(auto_error=False)

def get_current_user(
    creds: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
    session: Session = Depends(get_session),
):
    if creds is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Pas autenthifié")
    user_id = decode_token(creds.credentials)
    user = session.get(User, user_id) if user_id is not None else None
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token expiré ou invalide")
    if user.blocked:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Compte bloqué")
    return user


def require_admin(user: User = Depends(get_current_user)):
    if not user.admin:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Accès qu'aux comptes admin")
    return user
