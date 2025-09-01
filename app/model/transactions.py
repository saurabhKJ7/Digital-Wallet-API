from pydantic import Field
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel   
from .user import User
from sqlmodel import Field
from sqlalchemy.orm import Relationship
from sqlalchemy.orm import Mapped
from .user import User



class TransactionUser(SQLModel):
    id: int = Field(default_factory=lambda: 0)
    username: str = Field(default="")

class TransactionReference(SQLModel):
    id: int = Field(default_factory=lambda: 0)
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())

class TransactionRecipient(SQLModel):
    id: int = Field(default_factory=lambda: 0)
    username: str = Field(default="")

class TransactionBase(SQLModel):
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(TransactionBase):
    pass

class TransactionResponse(SQLModel):
    id: int = Field(default_factory=lambda: 0)
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())

class TransactionType(Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"

class Transaction(SQLModel, table_name="transactions"):
    id: int = Field(default_factory=lambda: 0)
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())
    transaction_type: TransactionType = Field(default=TransactionType.CREDIT)
    reference_transaction_id: int = Field(default_factory=lambda: 0)
    recipient_user_id: int = Field(default_factory=lambda: 0)

    user: User = Relationship(back_populates="transactions")
    recipient_user: User = Relationship(back_populates="recipient_transactions")
    