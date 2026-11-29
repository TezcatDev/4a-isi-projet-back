from models import User, Closure
from schemas import UserOut
from sqlmodel import Session, select
from datetime import date

def user_out(u: User) -> UserOut:
    return UserOut(id=u.id, username=u.name, is_admin=u.admin, is_blocked=u.blocked)

def isClosed(session: Session, d: date) -> bool:
    request = select(Closure).where(Closure.start_date <= d, Closure.end_date >= d)
    return session.exec(request).first() is not None