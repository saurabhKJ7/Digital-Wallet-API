from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from app.database import get_db
from app.model.user import User, UserBase
from app.crud.crud import (
    create_user as crud_create_user,
    get_user as crud_get_user, 
    update_user as crud_update_user, 
    delete_user as crud_delete_user, 
    get_all_users, 
    get_wallet_balance, 
    add_money_to_wallet, 
    withdraw_money_from_wallet, 
    transfer_money_between_users, 
    get_all_transactions, 
    get_transaction_by_user_id,
    get_transaction_by_id,
    create_transaction, 
    update_transaction, 
    delete_transaction
)
from app.model.transactions import Transaction, TransactionCreate, TransactionUpdate, TransactionResponse, TransactionBase
from datetime import datetime

router = APIRouter()

@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    return get_all_users(db)

@router.get("/users/{user_id}")
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    return crud_get_user(user_id, db)

@router.post("/users")
def create_user_route(user: UserBase, db: Session = Depends(get_db)):
    return crud_create_user(user, db)

@router.put("/users/{user_id}")
def update_user_route(user_id: int, user: UserBase, db: Session = Depends(get_db)):
    return crud_update_user(user_id, user, db)

@router.delete("/users/{user_id}")
def delete_user_route(user_id: int, db: Session = Depends(get_db)):
    return crud_delete_user(user_id, db)

@router.get("/wallet/{user_id}/balance")
def get_user_balance(user_id: int, db: Session = Depends(get_db)):
    return get_wallet_balance(user_id, db)

@router.post("/wallet/{user_id}/add-money")
def add_money(user_id: int, amount: float, db: Session = Depends(get_db)):
    return add_money_to_wallet(user_id, amount, db)

@router.post("/wallet/{user_id}/withdraw")
def withdraw_money(user_id: int, amount: float, db: Session = Depends(get_db)):
    return withdraw_money_from_wallet(user_id, amount, db)

@router.post("/wallet/transfer")
def transfer_money(sender_user_id: int, recipient_user_id: int, amount: float, db: Session = Depends(get_db)):
    # Create a basic transaction object for the transfer
    transaction_data = TransactionBase(
        amount=amount,
        description=f"Transfer from user {sender_user_id} to user {recipient_user_id}",
        created_at=datetime.now()
    )
    return transfer_money_between_users(sender_user_id, recipient_user_id, amount, transaction_data, db)

@router.get("/transactions")
def get_all_transactions_route(db: Session = Depends(get_db)):
    return get_all_transactions(db)

@router.get("/transactions/{user_id}")
def get_transactions_by_user_id_route(user_id: int, offset: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return get_transaction_by_user_id(user_id, offset, limit, db)

@router.get("/transactions/detail/{transaction_id}")
def get_transaction_by_id_route(transaction_id: int, offset: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return get_transaction_by_id(transaction_id, offset, limit, db)
    
