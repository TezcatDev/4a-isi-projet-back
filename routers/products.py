from schemas import ProductIn, ProductOut, ProductStockIn, ProductUpdate
from models import Product
from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database import get_session

router= APIRouter(prefix="/products", tags=["products"])

@router.get("", response_model=list[ProductOut], summary = "List all products")
def list_products(only_available: bool = False, session: Session = Depends(get_session)):
    command = select(Product)
    if only_available:
        command = command.where(Product.available == True)
    return session.exec(command).all()


    