from schemas import ProductIn, ProductOut, ProductStockIn, ProductUpdate
from models import Product
from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlmodel import Session, select
from database import get_session
from dependencies import require_admin
from sqlalchemy.exc import IntegrityError


router= APIRouter(prefix="/products", tags=["products"])

@router.get("", response_model=list[ProductOut], summary = "List all products")
def list_products(only_available: bool = False, session: Session = Depends(get_session)):
    command = select(Product)
    if only_available:
        command = command.where(Product.available == True)
    return session.exec(command).all()

def _getHelper(session: Session, pid: int) -> Product:
    product = session.get(Product, pid)
    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Produit introuvable")
    return product

@router.get("/{id}", response_model=ProductOut, summary="Get a product ")
def get_product(id: int, session: Session = Depends(get_session)):
    return _getHelper(session, id)

@router.post("", response_model=ProductOut, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(require_admin)], summary="Create one product")
def create_product(data: ProductIn, session: Session = Depends(get_session)):
    product = Product(**data.model_dump())
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

@router.patch("/{id}", response_model=ProductOut, dependencies=[Depends(require_admin)],
             summary="Update product")
def update_product(id: int, data: ProductUpdate, session: Session = Depends(get_session)):
    product = _getHelper(session, id)
    for x, y in data.model_dump(exclude_unset=True).items():
        setattr(product, x, y)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

#ROUTE ONLY ADMIN  
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT,
               dependencies=[Depends(require_admin)], summary="Delete one product")
def delete_product(id: int, session: Session = Depends(get_session)):
    product = _getHelper(session, id)
    try:
        session.delete(product)
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT,
                            "Produit déjà dans une commande/menu")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.patch("/{id}/stock", response_model=ProductOut, dependencies=[Depends(require_admin)],
              summary="alter stock/availability")
def update_stock(id: int, data: ProductStockIn, session: Session = Depends(get_session)):
    product = _getHelper(session, id)
    for x, y in data.model_dump(exclude_none=True).items():
        setattr(product, x, y)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product