from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.api import deps
from src.db.session import get_db
from src.models.user import User
from src.models.transaction import Transaction as TransactionModel
from src.schemas.transaction import TransactionCreate, Transaction
from src.services import transaction_service

router = APIRouter()

@router.post("/deposit", response_model=Transaction)
async def deposit(
    *,
    db: AsyncSession = Depends(get_db),
    transaction_in: TransactionCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    return await transaction_service.deposit(db, current_user.id, transaction_in)

@router.post("/withdraw", response_model=Transaction)
async def withdraw(
    *,
    db: AsyncSession = Depends(get_db),
    transaction_in: TransactionCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    return await transaction_service.withdraw(db, current_user.id, transaction_in)

@router.post("/transfer", response_model=Transaction)
async def transfer(
    *,
    db: AsyncSession = Depends(get_db),
    transaction_in: TransactionCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    return await transaction_service.transfer(db, current_user.id, transaction_in)

@router.get("/history", response_model=List[Transaction])
async def read_transactions(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    # Need to join with Account to get transactions for this user
    # Simplified: Get user's account first
    account = await transaction_service.get_account_by_user_id(db, current_user.id)
    
    # Query transactions where from_account or to_account is the user's account
    result = await db.execute(
        select(TransactionModel)
        .where(
            (TransactionModel.from_account_id == account.id) | 
            (TransactionModel.to_account_id == account.id)
        )
        .offset(skip)
        .limit(limit)
        .order_by(TransactionModel.timestamp.desc())
    )
    return result.scalars().all()
