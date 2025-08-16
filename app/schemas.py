from datetime import datetime
from pydantic import BaseModel, EmailStr, conint

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    user_id:int
    email: EmailStr
    created_at: datetime
    class Config:
        orm_mode= True  

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PostBase(BaseModel):
    title: str
    content:str
    published: bool = True
   

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    post_id:int 
    created_at: datetime
    user_id:int 
    user: UserResponse

    class Config:
        orm_mode= True  

class Post(BaseModel): 
    Post: PostResponse
    votes: int
    class Config:
        orm_mode= True 

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: int | None = None


class Vote(BaseModel):
    post_id: int
    direction: conint(ge=0, le=1)