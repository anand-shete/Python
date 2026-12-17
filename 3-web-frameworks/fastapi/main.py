from config.env import get_settings
from fastapi import FastAPI
from router import file_router, query_router, req_router, res_router, user_router

app = FastAPI(
    title="Simple FastAPI server",
    description="API created to learn about fastapi",
    version="1.0.0",
)
settings = get_settings()


@app.get("/")
def health_check():

    return {"message": "Hello World"}


app.include_router(query_router)
app.include_router(req_router, prefix="/req", tags=["Request router"])
app.include_router(res_router)
app.include_router(user_router)
app.include_router(file_router)