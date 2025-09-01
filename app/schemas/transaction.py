from pydantic import BaseModel, Field
from datetime import datetime
from sqlmodel import SQLModel
from enum import Enum
from .users import User
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import relationship

class TransactionType(Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"

class Transaction(SQLModel, table_name="transactions"):
    id: int = Field(default_factory=lambda: 0,index=True,primary_key=True)
    user_id: User = Field(default_factory=lambda: 0,index=True)
    transaction_type: TransactionType = Field(default=TransactionType.CREDIT,index=True)
    reference_transaction_id: int = Field(default_factory=lambda: 0,index=True)
    recipient_user_id: User = Field(default_factory=lambda: 0,index=True)
    amount: float = Field(default=0.0,index=True)
    description: str = Field(default="",index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(),index=True)
    updated_at: datetime = Field(default_factory=lambda: datetime.now(),index=True)

    user: User = Relationship(back_populates="transactions")