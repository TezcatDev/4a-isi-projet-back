from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import date
#auth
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

#products
class ProductIn(BaseModel):
    name:str= Field(min_length = 1, max_length= 100)
    description: Optional[str]
    quantity: int= Field(default=0, ge=0)
    price: int= Field(default= 0, ge=0)
    available: bool=True

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = None
    price: Optional[int] = Field(default=None, ge=0)

class ProductStockIn(BaseModel):
    quantity: Optional[int]= Field(default=None, ge=0)
    available: Optional[bool] = None

class ORM(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class ProductOut(ORM):
    id:int
    name:str
    description: Optional[str]
    quantity: int
    price: int
    available: bool

#closures
class TimeSlot(BaseModel):
    start_date:date
    end_date:date

class ClosureIn(TimeSlot):
    reason: Optional[str] = Field(default=None, max_length=300)

class ClosureOut(ClosureIn):
    model_config = ConfigDict(from_attributes=True)
    id:int
    id_admin: int

#menus

class MenuProductIn(BaseModel):
    id_product: int
    quantity: int = Field(default=1, gt=0)

class MenuProductOut(BaseModel):
    id_product: int
    name: str
    quantity: int

class AvailabilityIn(TimeSlot):
    weekday: int = Field(ge=1, le=7)

class AvailabilityOut(AvailabilityIn):
    model_config = ConfigDict(from_attributes=True)
    id: int

class MenuIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: Optional[str] = None
    quantity: int = Field(default=0, ge=0)
    price: int = Field(default=0, ge=0)
    products: list[MenuProductIn] = []
    availabilities: list[AvailabilityIn] = []

class MenuStockIn(BaseModel):
    quantity: int = Field(ge=0)

class MenuOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    quantity: int
    price: int
    products: list[MenuProductOut]
    availabilities: list[AvailabilityOut]

class MenuUpdateIn(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = None
    price: Optional[int] = Field(default=None, ge=0)
    products: Optional[list[MenuProductIn]] = None    

class OrderMenuIn(BaseModel):
    id_menu: int
    quantity: int = Field(default=1, gt=0)


class OrderProductIn(BaseModel):
    id_product: int
    quantity: int = Field(default=1, gt=0)


class OrderIn(BaseModel):
    pickup_date: Optional[date] = None
    menus: list[OrderMenuIn] = []
    products: list[OrderProductIn] = []


class OrderStatusIn(BaseModel):
    recovered: bool


class OrderMenuOut(ORM):
    id_menu: int
    quantity: int
    price: int


class OrderProductOut(ORM):
    id_product: int
    quantity: int
    price: int


class OrderOut(BaseModel):
    id: int
    recovered: bool
    order_date: date
    pickup_date: date
    recovered_date: Optional[date]
    id_user: int
    price: int
    menus: list[OrderMenuOut]
    products: list[OrderProductOut]
