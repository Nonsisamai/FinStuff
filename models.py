from sqlalchemy import Column,Integer,Float,String,DateTime
from datetime import datetime
from .database import Base

class Transaction(Base):
    __tablename__='transactions'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    amount = Column(Float, nullable=False)
    country = Column(String, nullable=False)
    merchant = Column(String, nullable=False)
    risk_score = Column(Integer, default=0)
    risk_status = Column(String, default='SAFE')
    created_at = Column(DateTime, default=datetime.utcnow)
