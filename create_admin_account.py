#aide en partie avec de l'IA sur les import à faire
import getpass
from sqlalchemy.exc import OperationalError
from sqlmodel import Session, select
from database import engine
from models import User
from security import hash_password
import sys
def main():
    username = input("Username de l'admin: ").strip()
    if len(username) < 4:
        sys.exit("minimum 4 caractères de long")

    password = getpass.getpass("Mot de passe: ")
    if len(password) < 8:
        sys.exit("minimum 8 caractères")
    if password != getpass.getpass("Confirmer mdp: "):
        sys.exit("Non identiques")

    try:
        with Session(engine) as session:
            if session.exec(select(User).where(User.name == username)).first():
                sys.exit("Username déjà choisi")
            session.add(User(name=username, hashed_pw=hash_password(password), admin=True))
            session.commit()
    except OperationalError:
        sys.exit("Erreur système")

    print(f"'{username}' créé")


if __name__ == "__main__":
    main()