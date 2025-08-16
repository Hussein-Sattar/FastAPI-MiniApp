from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .settings import settings


#TODO Change the password of postgre user
SQLALCHEMY_DATABASE_URL = settings.full_connection_string
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SesssionLocal = sessionmaker(autoflush=False, autocommit= False, bind=engine)

Base = declarative_base()

def get_db():
    db = SesssionLocal()
    try:
        yield db
    finally:
        db.close()