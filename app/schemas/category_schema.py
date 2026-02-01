from pydantic import BaseModel

class categoryCreateschema(BaseModel):
    name: str
    
class categoryResponseSchema(BaseModel):
    id: int
    name: str
    user_id: int

    class Config:
        from_attributes = True