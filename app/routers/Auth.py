from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..schemas import UserLogin, Token
from ..database import get_db
from ..models import User
from ..utils import verify
from ..oauth2 import create_access_token

router = APIRouter(tags= ["Authentication"])

@router.post("/login",
             response_model= Token)
def login(user_login:OAuth2PasswordRequestForm = Depends(), db:Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_login.username).first()
    if not user or not verify(user_login.password, user.password):
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= f"Invalide Credentials")
    
    access_token:Token= create_access_token(data={"user_id": user.user_id})
    #return token 
    return {
        "access_token": access_token,
        "token_type": "bearer",
          }


