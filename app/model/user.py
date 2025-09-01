from pydantic import Field
from datetime import datetime
from sqlmodel import SQLModel   
from typing import List
from .transactions import Transaction
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import Relationship


class UserBase(SQLModel):
    username: str = Field(default="")
    email: str = Field(default="")
    password: str = Field(default="")
    phone_number: str = Field(default="")

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    pass

class UserResponse(SQLModel):
    id: int = Field(default_factory=lambda: 0)
    username: str = Field(default="")
    email: str = Field(default="")
    phone_number: str = Field(default="")
    balance: float = Field(default=0.0)
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())

class User(SQLModel, table_name="users"):
    id: int = Field(default_factory=lambda: 0)  
    username: str = Field(default="")   
    email: str = Field(default="")
    password: str = Field(default="")
    phone_number: str = Field(default="")
    balance: float = Field(default=0.0)
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())
    transactions: Mapped[List[Transaction]] = Relationship(back_populates="user")
    recipient_transactions: Mapped[List[Transaction]] = Relationship(back_populates="recipient_user")