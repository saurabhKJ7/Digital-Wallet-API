#business logic for the digital wallet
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

def create_user(user: UserBase, db: Session):
    db_user = User(
        username=user.username,
        email=user.email,
        password=user.password,
        phone_number=user.phone_number,
        balance=0.0,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(user_id: int, db: Session):
    return db.query(User).filter(User.id == user_id).first()

def update_user(user_id: int, user: UserBase, db: Session):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    for field, value in user.dict(exclude_unset=True).items():
        setattr(db_user, field, value)
    
    db_user.updated_at = datetime.now()
    db.commit()
    db.refresh(db_user)
    return db_user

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
    return transaction

def update_transaction(transaction_id: int, transaction: TransactionUpdate, db: Session):
    db_transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not db_transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    for field, value in transaction.dict(exclude_unset=True).items():
        setattr(db_transaction, field, value)
    
    db_transaction.updated_at = datetime.now()
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def delete_transaction(transaction_id: int, db: Session):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(transaction)
    db.commit()
    return {"message": "Transaction deleted successfully"}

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
    return user

def withdraw_money_from_wallet(user_id: int, amount: float, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    if user.balance < amount:
        raise HTTPException(status_code=400, detail="Insufficient balance to withdraw")
    user.balance -= amount
    db.commit()
    db.refresh(user)
    return user

def transfer_money_between_users(sender_user_id: int, recipient_user_id: int, amount: float, transaction: TransactionBase, db: Session):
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
    
    # Create sender transaction
    sender_transaction = Transaction(
        amount=amount,
        description=f"Transfer to {recipient_user.username}",
        created_at=datetime.now(),
        updated_at=datetime.now(),
        transaction_type=TransactionType.TRANSFER_OUT,
        user_id=sender_user.id,
        recipient_user_id=recipient_user.id
    )
    
    # Create recipient transaction
    recipient_transaction = Transaction(
        amount=amount,
        description=f"Transfer from {sender_user.username}",
        created_at=datetime.now(),
        updated_at=datetime.now(),
        transaction_type=TransactionType.TRANSFER_IN,
        user_id=recipient_user.id,
        recipient_user_id=sender_user.id
    )
    
    db.add(sender_transaction)
    db.add(recipient_transaction)
    db.commit()
    
    db.refresh(sender_user)
    db.refresh(recipient_user)
    
    return {
        "sender": sender_user,
        "recipient": recipient_user,
        "amount": amount,
        "message": "Transfer completed successfully"
    }

def get_all_transactions(db: Session):
    transactions = db.query(Transaction).all()
    return transactions

def get_transaction_by_user_id(user_id: int, offset: int, limit: int, db: Session):
    transactions = db.query(Transaction).filter(Transaction.user_id == user_id).offset(offset).limit(limit).all()
    return transactions

def get_transaction_by_id(transaction_id: int, offset: int, limit: int, db: Session):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).offset(offset).limit(limit).first()
    return transaction







    
    

