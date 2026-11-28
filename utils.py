from models import User
from schemas import UserOut

def user_out(u: User) -> UserOut:
    return UserOut(id=u.id, username=u.name, is_admin=u.admin, is_blocked=u.blocked)