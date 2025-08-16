from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_hostname:str 
    database_port:str 
    database_password:str 
    database_name:str 
    database_username:str
    full_connection_string:str

    secret_key:str
    algorithm:str
    access_token_expire_mints:int

    class Config:
        env_file = ".env"



settings = Settings()