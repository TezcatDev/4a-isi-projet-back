from fastapi import FastAPI
from routers import auth, products, closures, menus
from database import create_db
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(auth.router)
app.include_router(auth.me_router)   
app.include_router(products.router) 
app.include_router(closures.router)
app.include_router(menus.py)