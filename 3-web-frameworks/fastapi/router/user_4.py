from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, status
from models import Item
from schemas import UserLogin, UserSignup
from utils.user import hash_password, verify_password

router = APIRouter(prefix="/user", tags=["User router"])


# if pydantic schema, it is treated as req.body
@router.post("/simple", status_code=status.HTTP_200_OK)
def simple_handler(item: Item):
    return f"request.body is {item}"


# handle application/x-www-form-urlencoded paylods
@router.post("/signup", status_code=status.HTTP_201_CREATED)
async def signup_user(user: Annotated[UserSignup, Form()], req: Request):
    secure_hash = hash_password(user.password)
    print(dict(await req.form()))

    return {"message": "User registered successfully", "secure_hash": secure_hash}


@router.post("/login", status_code=status.HTTP_200_OK)
def login_user(user: Annotated[UserLogin, Form()]):
    db_password = hash_password("secret")

    is_valid = verify_password(user.password, db_password)
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password"
        )

    return {"message": "Login successful"}
