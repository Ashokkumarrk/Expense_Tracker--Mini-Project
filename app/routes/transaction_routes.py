from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.transaction import Transaction
from app.schemas.transaction_schema import TransactionCreateSchema, responseCreateSchema

from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/transactions", tags=["Transactions"])


# ✅ Create Transaction (income/expense)
@router.post("/", response_model=responseCreateSchema)
def create_transaction(
    txn_data: TransactionCreateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Basic validation
    if txn_data.type not in ["income", "expense"]:
        raise HTTPException(status_code=400, detail='type must be "income" or "expense"')

    new_txn = Transaction(
        type=txn_data.type,
        amount=txn_data.amount,
        description=txn_data.description,
        category_id=txn_data.category_id,
        user_id=current_user.id   
    )

    db.add(new_txn)
    db.commit()
    db.refresh(new_txn)

    return new_txn


# ✅ List all transactions
@router.get("/", response_model=list[responseCreateSchema])
def list_transactions(db: Session = Depends(get_db)):
    txns = db.query(Transaction).filter(Transaction.user_id == get_current_user).all()
    return txns
