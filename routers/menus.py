from fastapi import APIRouter, Depends, Response, status

router = APIRouter(prefix="/menus", tags=["menus"])

@router.get("", response_model= list[MenuOut], summary= "list menus and if we put a date, only ones concerned")
@router.get("/{id}", response_model=MenuOut, summary="get a menu")
@router.post("",response_model=MenuOut, summary="Create a menu", status_code=HTTP_201_CREATED) #admin only
@router.delete("/{id}", summary="delete a menu", status_code= HTTP_204_NO_CONTENT) #admin
@router.put("/{id}/availability", response_model=list[AvailabilityOut], summary="replace availability from a menu") #admin only
@router.patch("/{id}/stock", response_model=MenuOut, summary="set stock in a menu") #admin