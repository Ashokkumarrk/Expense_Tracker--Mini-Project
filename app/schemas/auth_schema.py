from pydantic import BaseModel, EmailStr
    
class registerschema(BaseModel):
    name: str
    email: EmailStr
    password: str
    
class loginschema(BaseModel):
    email: EmailStr
    password: str