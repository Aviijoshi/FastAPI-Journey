from pydantic import BaseModel

class ProductDTO(BaseModel):
    id:int 
    title:str
    # default 0 dedia h
    price:int = 0
    count:int = 0


class UserSchema(BaseModel):
    name:str
    username:str
    password:str
    email:str