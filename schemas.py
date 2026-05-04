from pydantic import BaseModel

class TransactionCreate(BaseModel):
    user_id:int
    amount:float
    country:str
    merchant:str

class TransactionResponse(TransactionCreate):
    id:int
    risk_score:int
    risk_status:str
    class Config:
        from_attributes=True
