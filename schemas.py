from pydantic import BaseModel, Field

class RegisterIn(BaseModel):
    username: str = Field(min_length=3, max_length=100)

class LoginIn(BaseModel):
    username: str
    password: str
   
class UserOut(BaseModel):
    id: int
    username: str
    is_admin: bool
    is_blocked: bool

class RegisterOut(BaseModel):
    user: UserOut
    generated_password: str   

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ChangePasswordIn(BaseModel):
    old_password: str
    new_password: str = Field(min_length=8, max_length=64)
