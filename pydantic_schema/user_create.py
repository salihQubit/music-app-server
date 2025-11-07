from pydantic import BaseModel

class UserSignUp(BaseModel):#usersign inherits the BaseModel class its used to accept the credential form the user 
    name: str
    email: str
    password: str