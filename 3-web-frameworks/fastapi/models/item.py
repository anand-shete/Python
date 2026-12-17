from uuid import UUID

from pydantic import BaseModel


class Item(BaseModel):
    item_id: UUID
    price: float
    quantity: int
    tax: int | None
    in_stock: bool
