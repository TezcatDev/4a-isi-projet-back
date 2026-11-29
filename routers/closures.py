from models import Closure, User
from fastapi import APIRouter, Depends, Response, status, HTTPException
from schemas import ClosureIn, ClosureOut
from database import get_session
from sqlmodel import Session, select
from dependencies import require_admin

router = APIRouter(prefix="/closures", tags=["closures"])

@router.get("", response_model=list[ClosureOut], summary ="List all closures")
def list_closes(session:Session = Depends(get_session)):
    return session.exec(select(Closure).order_by(Closure.start_date)).all()

#admin only
@router.post("", response_model=ClosureOut, status_code=status.HTTP_201_CREATED, summary="Create a closure")
def add_close(data: ClosureIn, admin: User = Depends(require_admin),session: Session = Depends(get_session)):
    closure = Closure(**data.model_dump(), id_admin=admin.id)
    session.add(closure)
    session.commit()
    session.refresh(closure)
    return closure
    
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete the closure linked to its id")
def delete_close(id:int, session:Session = Depends(get_session), admin: User = Depends(require_admin)):
    closure = session.get(Closure, id)
    if closure is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Fermeture non trouvée")
    session.delete(closure)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)