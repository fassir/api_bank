from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException
from src.models.account import Account
from src.models.transaction import Transaction
from src.schemas.transaction import TransactionCreate

async def get_account_by_user_id(db: AsyncSession, user_id: int) -> Account:
    result = await db.execute(select(Account).where(Account.user_id == user_id))
    account = result.scalars().first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found for user")
    return account

async def get_account_by_number(db: AsyncSession, account_number: str) -> Account:
    result = await db.execute(select(Account).where(Account.account_number == account_number))
    account = result.scalars().first()
    return account # may be None

async def deposit(db: AsyncSession, user_id: int, transaction_in: TransactionCreate) -> Transaction:
    if transaction_in.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    
    account = await get_account_by_user_id(db, user_id)
    
    account.balance += transaction_in.amount
    
    transaction = Transaction(
        to_account_id=account.id,
        amount=transaction_in.amount,
        type="deposit"
    )
    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)
    return transaction

async def withdraw(db: AsyncSession, user_id: int, transaction_in: TransactionCreate) -> Transaction:
    if transaction_in.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    
    account = await get_account_by_user_id(db, user_id)
    
    if account.balance < transaction_in.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")
    
    account.balance -= transaction_in.amount
    
    transaction = Transaction(
        from_account_id=account.id,
        amount=transaction_in.amount,
        type="withdraw"
    )
    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)
    return transaction

async def transfer(db: AsyncSession, user_id: int, transaction_in: TransactionCreate) -> Transaction:
    if transaction_in.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    
    if not transaction_in.to_account_number:
        raise HTTPException(status_code=400, detail="Destination account number required")
    
    from_account = await get_account_by_user_id(db, user_id)
    to_account = await get_account_by_number(db, transaction_in.to_account_number)
    
    if not to_account:
        raise HTTPException(status_code=404, detail="Destination account not found")
        
    if from_account.id == to_account.id:
        raise HTTPException(status_code=400, detail="Cannot transfer to same account")
    
    if from_account.balance < transaction_in.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")
    
    # Atomic transfer
    from_account.balance -= transaction_in.amount
    to_account.balance += transaction_in.amount
    
    transaction = Transaction(
        from_account_id=from_account.id,
        to_account_id=to_account.id,
        amount=transaction_in.amount,
        type="transfer"
    )
    
    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)
    return transaction
