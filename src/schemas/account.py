from pydantic import BaseModel
from typing import Optional
from src.schemas.user import User

class AccountBase(BaseModel):
    account_number: str

class AccountCreate(AccountBase):
    pass

class Account(AccountBase):
    id: int
    user_id: int
    balance: float
    user: Optional[User] = None

    class Config:
        from_attributes = True
