import uuid
import bcrypt
from fastapi import Depends, HTTPException
from models.user import User
from pydantic_schema.user_create import UserSignUp
from __data_base import get_db
from fastapi import APIRouter
from sqlalchemy.orm import Session

from pydantic_schema.user_login import UserLogin

router = APIRouter()

@router.post("/sign_up", status_code=201, response_description="Registered Succesfully.") 
def signup_user(user: UserSignUp, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.email == user.email).first()
    if user_db:
        raise HTTPException(status_code=400, detail="User is already registered")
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


@router.post("/login",status_code=201, response_description="Succesfully logged in.")
def user_login(user:UserLogin, db : Session = Depends(get_db)):
    # lets check weather the user is registered or not 
    registered_user = db.query(User).filter(User.email == user.email).first()
    
    if not registered_user:
        raise HTTPException(status_code=400, detail="User with this email doesn't exist! ")
    is_match = bcrypt.checkpw(user.password.encode(), registered_user.password)
    if not is_match:
        raise HTTPException(status_code = 400 , detail="Password incorrect!")
    return registered_user
 