from fastapi import FastAPI
from routers import auth, products, closures, menus, users, orders
from database import create_db
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield



app = FastAPI(lifespan=lifespan)

#config cors pour autoriser les requêtes du front
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(auth.me_router)   
app.include_router(products.router) 
app.include_router(closures.router)
app.include_router(menus.router)
app.include_router(users.router)
app.include_router(orders.router)