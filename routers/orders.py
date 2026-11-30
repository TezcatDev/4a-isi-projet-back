from fastapi import APIRouter,Depends, HTTPException, Response, status
from schemas import (OrderOut, OrderMenuOut, OrderProductOut, OrderStatusIn)
from models import (Order, Menu, OrderMenu, OrderProduct, User, Product)
from sqlmodel import Session, select
from dependencies import get_current_user, require_admin
from utils import isClosed
from database import get_session
from typing import Optional
from datetime import date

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
def cancel_order(id: int, user: User = Depends(get_current_user),
                 session: Session = Depends(get_session)):
    order = session.get(Order, id)
    if order is None or (order.id_user != user.id and not user.admin):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Commade introuvable")
    if order.recovered:
        raise HTTPException(status.HTTP_409_CONFLICT, "Commande déjà récupérée")
    if not user.admin and order.pickup_date <= date.now():
        raise HTTPException(status.HTTP_409_CONFLICT, "Date limite dépassée")

    for om in session.exec(select(OrderMenu).where(OrderMenu.id_order == id)).all():
        menu = session.get(Menu, om.id_menu)
        menu.quantity += om.quantity
        session.add(menu)
    for op in session.exec(select(OrderProduct).where(OrderProduct.id_order == id)).all():
        product = session.get(Product, op.id_product)
        product.quantity += op.quantity
        session.add(product)

    session.delete(order)  # orders_menu / orders_product partent en ON DELETE CASCADE
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.get("", response_model=list[OrderOut],dependencies=[Depends(require_admin)], summary="List all orders") #admin only
def list_orders(recovered: Optional[bool] = None, user_id: Optional[int] =None, session: Session = Depends(get_session)):
    request = select(Order).order_by(Order.pickup_date)
    if recovered is not None:
        request = request.where(Order.recovered==recovered)
    if user_id is not None:
        request = request.where(Order.id_user ==user_id)
    return [buildOrder(session, order) for order in session.exec(request).all()]


@router.patch("/{id}/status", response_model=OrderOut,dependencies=[Depends(require_admin)], summary="Mark order as picked/not picked") #admin only
def set_statut(id:int, data: OrderStatusIn, session: Session  = Depends(get_session)):
    order =session.get(Order,id)
    if order is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Commande introuvable")
    order.recovered = data.recovered
    order.recovered_date = date.now() if data.recovered else None
    session.add(order)
    session.commit()
    session.refresh(order)
    return buildOrder(session, order)