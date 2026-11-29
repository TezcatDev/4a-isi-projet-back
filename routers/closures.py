from models import Closure
from fastapi import APIRouter, Depends, Response, status
from schemas import ClosureIn, ClosureOut

router = APIRouter(prefix="/closures", tags=["closures"])

@router.get("", response_model=list[ClosureOut], summarry ="List all closures")
def temp():return None
@router.post("", response_model=ClosureOut, status_code=status.HTTP_201_CREATED, summary="Create a closure")
def temp():return None
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete the closure linked to its id")
def temp():return None