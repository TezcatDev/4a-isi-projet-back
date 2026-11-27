from datetime import date, datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True, index=True)
    hashed_pw: str = Field(max_length=255)
    admin: bool = False
    blocked: bool = False


class Closure(SQLModel, table=True):
    __tablename__ = "closure"
    id: Optional[int] = Field(default=None, primary_key=True)
    start_date: date
    end_date: date
    id_admin: int = Field(foreign_key="users.id")
    reason: Optional[str] = Field(default=None, max_length=255)


class Product(SQLModel, table=True):
    __tablename__ = "product"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=100)
    description: Optional[str] = None
    quantity: int = 0
    price: int = 0  
    available: bool = True


class Menu(SQLModel, table=True):
    __tablename__ = "menu"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=100)
    description: Optional[str] = None
    quantity: int = 0
    price: int = 0 


class Availability(SQLModel, table=True):
    __tablename__ = "availability"
    id: Optional[int] = Field(default=None, primary_key=True)
    id_menu: int = Field(foreign_key="menu.id")
    start_date: date
    end_date: date
    weekday: int  #Lundi = 1, Dimanche = 7


class MenuProduct(SQLModel, table=True):
    __tablename__ = "menu_product"
    id_menu: int = Field(foreign_key="menu.id", primary_key=True)
    id_product: int = Field(foreign_key="product.id", primary_key=True)
    quantity: int = 1


class Order(SQLModel, table=True):
    __tablename__ = "orders"
    id: Optional[int] = Field(default=None, primary_key=True)
    recovered: bool = False
    order_date: datetime = Field(default_factory=datetime.now)
    pickup_date: datetime
    recovered_date: Optional[datetime] = None
    id_user: int = Field(foreign_key="users.id")
    price: int = 0


class OrderMenu(SQLModel, table=True):
    __tablename__ = "orders_menu"
    id_order: int = Field(foreign_key="orders.id", primary_key=True)
    id_menu: int = Field(foreign_key="menu.id", primary_key=True)
    quantity: int = 1
    price: int = 0  #prix unitaire au moment où la commande a été faite


class OrderProduct(SQLModel, table=True):
    __tablename__ = "orders_product"
    id_order: int = Field(foreign_key="orders.id", primary_key=True)
    id_product: int = Field(foreign_key="product.id", primary_key=True)
    quantity: int = 1
    price: int = 0  #prix unitaire au moment où la commande a été faite