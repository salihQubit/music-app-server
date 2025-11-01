import uuid
import bcrypt
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import TEXT, VARCHAR, Column, Integer, LargeBinary, String, create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base



app = FastAPI()
DATABASE_URL = "postgresql://postgres:salah1997@localhost:5432/musicapp"

engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

db = Sessionlocal()

class UserSign(BaseModel):
    name: str
    email: str
    password: str
Base = declarative_base()
class User(Base):
    __tablename__ = "users"
    id = Column(TEXT, primary_key=True, index=True)
    name = Column(VARCHAR(100), nullable=False)
    email = Column(VARCHAR(100), unique=True, index=True, nullable=False)
    password = Column(LargeBinary, nullable=False)

@app.post("/sign_up")
def test(user: UserSign):
    user_db = db.query(User).filter(User.email == user.email).first()
    if user_db:
        raise HTTPException(status_code=400, detail="Email already registered")
    bcrypted_password = bcrypt.hashpw(user.password.encode(), bcrypt.gensalt())
    user_db = User(
        id = str(uuid.uuid4()),
        name=user.name,
        email=user.email,
        password=bcrypted_password
    )

    db.add(user_db)
    db.flush()
    db.commit()
    db.refresh(user_db)
    return user_db
    pass
Base.metadata.create_all(engine)