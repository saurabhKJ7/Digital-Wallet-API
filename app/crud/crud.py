from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.model.user import User, UserBase
from app.model.transactions import Transaction
from app.model.transactions import TransactionType
from app.model.transactions import TransactionUser
from app.model.transactions import TransactionReference
from app.model.transactions import TransactionRecipient
from app.model.transactions import TransactionBase
from app.model.transactions import TransactionCreate
from app.model.transactions import TransactionUpdate
from app.model.transactions import TransactionResponse

def create_user(user: User, db: Session):
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "User created successfully"}

def get_user(user_id: int, db: Session):
    return db.query(User).filter(User.id == user_id).first()

def update_user(user: User, db: Session):
    user= db.query(User).filter(User.id == user.id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.username = user.username
    user.phone_number = user.phone_number
    user.updated_at = datetime.now()
    db.commit()
    db.refresh(user)
    return {"message": "User updated successfully"}

def delete_user(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}

def get_all_users(db: Session):
    return db.query(User).all()

def create_transaction(transaction: Transaction, db:Session):
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return TransactionCreate

def update_transaction(transaction: Transaction, db: Session):
    transaction= db.query(Transaction).filter(Transaction.id == transaction.id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    transaction.amount = transaction.amount
    transaction.description = transaction.description
    transaction.created_at = transaction.created_at
    transaction.updated_at = transaction.updated_at
    db.commit()
    db.refresh(transaction)
    return TransactionUpdate


def delete_transaction(transaction_id: int, db: Session):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(transaction)
    db.commit()
    return TransactionBase

def get_wallet_balance(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user.balance

def add_money_to_wallet(user_id: int, amount: float, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.balance += amount
    db.commit()
    db.refresh(user)
    return UserBase

def withdraw_money_from_wallet(user_id: int, amount: float, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.balance < amount:
        raise HTTPException(status_code=400, detail="Insufficient balance to withdraw")
    user.balance -= amount
    db.commit()
    db.refresh(user)
    return UserBase

def transfer_money_between_users(sender_user_id: int, recipient_user_id: int, amount: float, transaction: Transaction, db: Session):
    sender_user = db.query(User).filter(User.id == sender_user_id).first()
    recipient_user = db.query(User).filter(User.id == recipient_user_id).first()
    if not sender_user:
        raise HTTPException(status_code=404, detail="Sender user not found")
    if not recipient_user:
        raise HTTPException(status_code=404, detail="Recipient user not found")
    if sender_user.balance < amount:
        raise HTTPException(status_code=400, detail="Insufficient balance to transfer")
    sender_user.balance -= amount
    recipient_user.balance += amount
    transaction.amount = amount
    transaction.description = "Transfer to " + recipient_user.username
    transaction.created_at = datetime.now()
    transaction.updated_at = datetime.now()
    transaction.transaction_type = TransactionType.TRANSFER_OUT
    transaction.reference_transaction_id = transaction.id
    transaction.recipient_user_id = recipient_user.id   
    transaction.user_id = sender_user.id    
    create_transaction(transaction, db)    
    transaction.amount = amount
    transaction.description = "Transfer from " + recipient_user.username
    transaction.created_at = datetime.now()
    transaction.updated_at = datetime.now()
    transaction.transaction_type = TransactionType.TRANSFER_IN
    transaction.reference_transaction_id = transaction.id
    transaction.recipient_user_id = sender_user.id   
    transaction.user_id = recipient_user.id
    create_transaction(transaction, db)
    db.commit()
    db.refresh(sender_user)
    db.refresh(recipient_user)
    db.refresh(transaction)
    return sender_user, recipient_user, TransactionCreate

    
    

