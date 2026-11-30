from fastapi import APIRouter,Depends, HTTPException, Response, status
from schemas import (OrderOut, OrderMenuOut, OrderProductOut)
from models import (Order, Menu, OrderMenu, OrderProduct, User, Product)
from sqlmodel import Session, select
from dependencies import get_current_user, require_admin
from utils import isClosed
from database import get_session

router= APIRouter(prefix="/orders", tags=["orders"])

@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED,summary="Placean order logged only")

def buildOrder(session: Session, order: Order) -> OrderOut:
    menus = session.exec(select(OrderMenu).where(OrderMenu.id_order == order.id)).all()
    products = session.exec(select(OrderProduct).where(OrderProduct.id_order == order.id)).all()
    return OrderOut(**order.model_dump(), menus=[OrderMenuOut.model_validate(m) for m in menus], products=[OrderProductOut.model_validate(p) for p in products],)

@router.get("/me", response_model=list[OrderOut], summary="get orders from the logged user")
def my_orders(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    orders = session.exec(select(Order).where(Order.id_user == user.id).order_by(Order.pickup_date.desc())).all()
    return [buildOrder(session, o) for o in orders]

@router.post("/{id}/cancel", status_code=status.HTTP_204_NO_CONTENT,summary="Cancel an order (owner or admin) and update back the stock")
def temp(id: int): return None
@router.get("", response_model=list[OrderOut],summary="List all orders") #admin only
def temp(): return None
@router.patch("/{id}/status", response_model=OrderOut, summary="Mark order as picked/not picked") #admin only
def temp(id: int): return None