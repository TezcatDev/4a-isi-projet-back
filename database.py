import os

from sqlalchemy import event
from sqlmodel import Session, create_engine, SQLModel

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./db/db_pol-eat-heck.db")

#lève le blocage d'sqlite pour traiterr plusieurs requêtes en parallèle sur différents threads
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})


#pour activer les FK
@event.listens_for(engine, "connect")
def _enable_foreign_keys(dbapi_conn, _record):
    cur = dbapi_conn.cursor()
    cur.execute("PRAGMA foreign_keys=ON")
    cur.close()


def get_session():
    with Session(engine) as session:
        yield session

def create_db():
    import models
    SQLModel.metadata.create_all(engine) 