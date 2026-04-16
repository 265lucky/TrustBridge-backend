from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.transaction import TransactionCreate
import uuid
from datetime import datetime

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/create")
def create_transaction(data: TransactionCreate, db: Session = Depends(get_db)):

    transaction_id = str(uuid.uuid4())

    query = """
    INSERT INTO transactions (
        id,
        buyer_id,
        seller_id,
        product_name,
        amount,
        seller_account,
        status,
        created_at
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        transaction_id,
        data.buyer_id,
        data.seller_id,
        data.product_name,
        data.amount,
        data.seller_account,
        "READY_FOR_PAYMENT",
        datetime.utcnow()
    )

    db.execute(query, values)
    db.commit()

    return {
        "message": "Transaction created",
        "transaction_id": transaction_id,
        "status": "READY_FOR_PAYMENT"
    }