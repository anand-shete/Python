from typing import Annotated

from fastapi import APIRouter, Query

router = APIRouter(prefix="/params", tags=["query and path params"])


# path params
@router.get("/items/{item_id}")
def read_item_path_param(item_id: str):
    return {"item_id": item_id}


# if no path params and no pydantic schema, it is treated as query param
@router.get("/users")
def read_multiple_path_and_query_params(
    name: Annotated[str | None, Query()],
    age: Annotated[int, Query()],
):
    return {
        "query_param_name": name,
        "query_param_age": age,
    }
