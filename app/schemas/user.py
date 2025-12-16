from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: int 
    password: int

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_typeL: str