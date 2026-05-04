from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import Base, engine, SessionLocal
from .models import Transaction
from .schemas import TransactionCreate, TransactionResponse
from .risk import calculate_risk

Base.metadata.create_all(bind=engine)
app = FastAPI(title='Smart Finance Risk Engine')

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/health')
def health():
    return {'ok': True}

@app.post('/transactions', response_model=TransactionResponse)
def create_transaction(data: TransactionCreate, db: Session = Depends(get_db)):
    score,status = calculate_risk(data.amount,data.country,data.merchant)
    tx = Transaction(
        user_id=data.user_id,
        amount=data.amount,
        country=data.country,
        merchant=data.merchant,
        risk_score=score,
        risk_status=status
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx

@app.get('/transactions')
def list_transactions(db: Session = Depends(get_db)):
    return db.query(Transaction).all()
