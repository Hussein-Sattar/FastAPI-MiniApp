from jose import JWTError, jwt
from datetime import datetime, timedelta
from .schemas import Token, TokenData
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from .settings import settings

oauth_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = settings.secret_key
ALGORITHIM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINTES = settings.access_token_expire_mints

def create_access_token(data: dict):

    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, ALGORITHIM)
    return encoded_jwt

def verify_access_token(token:str, credentials_exception):
    payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHIM)
    id:str = payload.get("user_id")

    if id is None:
        raise credentials_exception
    print(TokenData(id=id))
    return TokenData(id= id)

def get_current_user(token:str = Depends(oauth_scheme)):
    credential_exception= HTTPException(status_code= status.HTTP_401_UNAUTHORIZED,
                                         detail=f"could not validate credentials", headers={"WWW-Authenticate": "Bearer"})
    return verify_access_token(token, credential_exception)