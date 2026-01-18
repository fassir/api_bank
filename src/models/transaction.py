import datetime
from sqlalchemy import Column, Integer, ForeignKey, Float, String, DateTime
from sqlalchemy.orm import relationship
from src.db.base_class import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    from_account_id = Column(Integer, ForeignKey("accounts.id"), nullable=True) # Null for deposits
    to_account_id = Column(Integer, ForeignKey("accounts.id"), nullable=True)   # Null for withdrawals
    amount = Column(Float, nullable=False)
    type = Column(String, nullable=False) # deposit, withdraw, transfer
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    from_account = relationship("Account", foreign_keys=[from_account_id], back_populates="sent_transactions")
    to_account = relationship("Account", foreign_keys=[to_account_id], back_populates="received_transactions")
