from fastapi import APIRouter

router = APIRouter(prefix="/res", tags=["Response router"])


@router.get("/", status_code=200)
def test_res():
    return {"message": "response router passed healthcheck", "status-code": "ok"}
