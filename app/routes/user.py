from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from app.database import get_db
from app.model.user import User
router = APIRouter()

@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.all())

@router.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.get(user_id))

@router.post("/users")
def create_user(user: User, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.create(user))

@router.put("/users/{user_id}")
def update_user(user_id: int, user: User, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.update(user_id, user))

@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.delete(user_id))

@router.get("/users/{user_id}/balance")
def get_user_balance(user_id: int, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.get_balance(user_id))

@router.post("/users/{user_id}/deposit")
def deposit(user_id: int, amount: float, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.deposit(user_id, amount))

@router.post("/users/{user_id}/withdraw")
def withdraw(user_id: int, amount: float, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.withdraw(user_id, amount))

@router.post("/users/{user_id}/transfer")
def transfer(user_id: int, amount: float, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.transfer(user_id, amount))

@router.get("/users/{user_id}/transactions")
def get_user_transactions(user_id: int, db: Session = Depends(get_db)):
    return User(table_name="users", table_data=User.get_transactions(user_id))
    
    