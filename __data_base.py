
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
    
DATABASE_URL = "postgresql://postgres:salah1997@localhost:5432/musicapp"

engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#session local handles for us the database transaction
def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close