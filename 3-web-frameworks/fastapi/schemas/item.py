from pydantic import BaseModel


class ItemCreate(BaseModel):
    name: str
    price: float
    description: str
    tax: float | None = None
