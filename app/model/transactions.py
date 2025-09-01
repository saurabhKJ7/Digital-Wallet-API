from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class TransactionUser(BaseModel):
    id: int = Field(default_factory=lambda: 0)
    username: str = Field(default="")

class TransactionReference(BaseModel):
    id: int = Field(default_factory=lambda: 0)
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())

class TransactionRecipient(BaseModel):
    id: int = Field(default_factory=lambda: 0)
    username: str = Field(default="")

class TransactionBase(BaseModel):
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(TransactionBase):
    pass

class TransactionResponse(BaseModel):
    id: int = Field(default_factory=lambda: 0)
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())

class Transaction(BaseModel):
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

class Transaction(BaseModel):
    id: int = Field(default_factory=lambda: 0)
    amount: float = Field(default=0.0)
    description: str = Field(default="")
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())
    transaction_type: TransactionType = Field(default=TransactionType.CREDIT)
    reference_transaction_id: int = Field(default_factory=lambda: 0)
    recipient_user_id: int = Field(default_factory=lambda: 0)
    