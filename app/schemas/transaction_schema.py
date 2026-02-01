from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TransactionCreateSchema(BaseModel):
    type: str
    amount: float
    description: Optional[str] = None
    category_id:  Optional[int] = None
    
class responseCreateSchema(BaseModel):
    id: int
    type: str
    amount: float
    description: Optional[str]
    user_id: int
    category_id: Optional[int]
    created_at: datetime
    
    class Config:
        from_attributes = True
        