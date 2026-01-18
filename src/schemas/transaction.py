from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0)

class TransactionCreate(TransactionBase):
    to_account_number: Optional[str] = None # For transfer
    type: str # deposit, withdraw, transfer

class Transaction(TransactionBase):
    id: int
    from_account_id: Optional[int]
    to_account_id: Optional[int]
    type: str
    timestamp: datetime

    class Config:
        from_attributes = True
