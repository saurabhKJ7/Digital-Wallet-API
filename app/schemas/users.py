from pydantic import BaseModel, Field
from datetime import datetime
from sqlmodel import SQLModel

class User(SQLModel, table_name="users"):
    id: int = Field(default_factory=lambda: 0)
    username: str = Field(default="")
    email: str = Field(default="")
    password: str = Field(default="")
    phone_number: str = Field(default="")
    balance: float = Field(default=0.0)
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())