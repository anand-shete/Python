from fastapi import APIRouter, Request, Response
from schemas import ItemCreate

router = APIRouter()


@router.get("/headers")
def read_headers(req: Request, res: Response):
    res.set_cookie("name", "value")
    return {"headers": req.headers}


# fastapi reads request body if using a DTO object as function argument
@router.post("/item")
def create_item(item: ItemCreate):
    return item
