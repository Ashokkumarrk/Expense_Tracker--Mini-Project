from sqlalchemy import Column,Integer,String,ForeignKey
from app.database import Base

class category(Base):
    __tablename__ = "categories"
    
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False,unique=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)