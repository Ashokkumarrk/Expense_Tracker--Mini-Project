from sqlalchemy import Column,Integer,String,ForeignKey,DateTime,Float, func
from app.database import Base

class Transaction(Base):
    __tablename__="transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column (String(50), nullable=False)
    amount = Column(Float, nullable=False)
    description = Column(String(255),nullable=False)
    
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)
    category_id=Column(Integer,ForeignKey("categories.id"),nullable = False)
    created_at = Column(DateTime(timezone=True),server_default=func.now())