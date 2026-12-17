from pydantic import BaseModel


class UserSignup(BaseModel):
    name: str
    email: str
    password: str
    age: int

class UserLogin(BaseModel):
    email:str
    password:str