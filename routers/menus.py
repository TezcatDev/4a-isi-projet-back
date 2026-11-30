from fastapi import APIRouter, Depends, Response, status, HTTPException
from schemas import (AvailabilityIn, AvailabilityOut, MenuIn, MenuOut,
                     MenuProductOut, MenuStockIn, MenuUpdateIn)
from datetime import date
from database import get_session
from dependencies import require_admin
from models import Menu, Product, MenuProduct, Availability, User
from sqlmodel import Session, select, delete
from utils import isClosed
from typing import Optional
from sqlalchemy.exc import IntegrityError


router = APIRouter(prefix="/menus", tags=["menus"])

def printMenus(session: Session, menu: Menu) -> MenuOut:
    rows = session.exec(select(MenuProduct, Product).join(Product, Product.id == MenuProduct.id_product)
                        .where(MenuProduct.id_menu == menu.id)).all()
    avails = session.exec(select(Availability).where(Availability.id_menu == menu.id)).all()
    return MenuOut(
        id=menu.id, name=menu.name, description=menu.description,
        quantity=menu.quantity, price=menu.price,
        products=[MenuProductOut(id_product=p.id, name=p.name, quantity=mp.quantity)
                  for mp, p in rows],
        availabilities=[AvailabilityOut.model_validate(a) for a in avails],
    )

@router.get("", response_model= list[MenuOut], summary= "list menus and if we put a date, only ones concerned")
def listing_menus(date: Optional[date] = None, session: Session = Depends(get_session)):
    request = select(Menu)
    if date is not None:
        if isClosed(session, date):
            return[]
        request=(request.join(Availability, Availability.id_menu == Menu.id).where(Availability.start_date <= date, Availability.end_date >= date,
                                                                                             Availability.weekday == date.isoweekday()).distinct())
    return [printMenus(session, m) for m in session.exec(request).all()]


def getHelper(session: Session, mid: int) -> Menu:
    menu = session.get(Menu, mid)
    if menu is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Menu introuvable")
    return menu

@router.get("/{id}", response_model=MenuOut, summary="get a menu")
def get_menu(id:int, session: Session = Depends(get_session)):
    return printMenus(session, getHelper(session,id))

@router.post("",response_model=MenuOut, summary="Create a menu", status_code=status.HTTP_201_CREATED) #admin only
def create_menu(data: MenuIn, admin: User = Depends(require_admin),session: Session = Depends(get_session)):
    list_id = [p.id_product for p in data.products]
    if len(set(list_id)) != len(list_id):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "produit en double dans le menu")
    for pid in list_id:
        if session.get(Product, pid) is None:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Produit pas reconnu, débuggage {pid}")
    menu = Menu(name=data.name, description=data.description,quantity=data.quantity, price=data.price)
    session.add(menu)
    session.flush()  # récupère menu.id
    for p in data.products:
        session.add(MenuProduct(id_menu=menu.id, id_product=p.id_product, quantity=p.quantity))
    for a in data.availabilities:
        session.add(Availability(id_menu=menu.id, **a.model_dump()))
    session.commit()
    session.refresh(menu)
    return printMenus(session, menu)

@router.delete("/{id}", summary="delete a menu", status_code= status.HTTP_204_NO_CONTENT) #admin
def delete_menu(id: int, admin: User = Depends(require_admin), session: Session = Depends(get_session)):
    menu = getHelper(session, id)
    try:
        session.delete(menu)
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Menu déjà dans une commande")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}/availability", response_model=list[AvailabilityOut], summary="replace availability from a menu") #admin only
def set_availability(id: int,  data: list[AvailabilityIn], admin: User = Depends(require_admin), session: Session = Depends(get_session)):
    getHelper(session, id) #vérifie que le menu id existe bien en base
    for old in session.exec(select(Availability).where(Availability.id_menu == id)).all():
        session.delete(old)
    new = [Availability(id_menu=id, **a.model_dump()) for a in data]
    session.add_all(new)
    session.commit()
    for a in new:
        session.refresh(a)
    return new

@router.patch("/{id}/stock", response_model=MenuOut, summary="set stock in a menu") #admin
def set_menu_stock(id: int, data: MenuStockIn,admin: User = Depends(require_admin), session: Session = Depends(get_session)):
    menu = getHelper(session, id)
    menu.quantity = data.quantity
    session.add(menu)
    session.commit()
    session.refresh(menu)
    return printMenus(session, menu)


@router.patch("/{id}",response_model=MenuOut, summary="Update a menu")
def update_menu(id: int, data: MenuUpdateIn, admin: User = Depends(require_admin),session: Session = Depends(get_session)):
    menu = getHelper(session, id)
    fields = data.model_dump(exclude_unset=True, exclude={"products"})
    for x, y in fields.items():
        setattr(menu, x, y)
    if data.products is not None:
        id_list = [p.id_product for p in data.products]
        if len(set(id_list)) != len(id_list):
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "produit en double dans le menu")
        for pid in id_list:
            if session.get(Product, pid) is None:
                raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Produit inconnu : débuggage {pid}")
        session.exec(delete(MenuProduct).where(MenuProduct.id_menu == id))
        for p in data.products:
            session.add(MenuProduct(id_menu=id, id_product=p.id_product, quantity=p.quantity))
    session.add(menu)
    session.commit()
    session.refresh(menu)
    return printMenus(session, menu)