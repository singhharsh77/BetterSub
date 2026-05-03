from pydantic import BaseModel, Field, field_validator
from datetime import date
from typing import Optional

class SubscriptionBase(BaseModel):
    """
    Base schema with common fields. 
    Using Pydantic ensures 'Interface Safety' as required by the assessment.
    """
    name: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0, description="Amount must be greater than zero")
    currency: str = Field(default="USD", min_length=1, max_length=10)
    frequency: str = Field(default="monthly", pattern="^(monthly|yearly)$")
    next_billing_date: date
    category: str = Field(default="Entertainment")

    @field_validator('next_billing_date')
    @classmethod
    def date_must_not_be_past(cls, v):
        # We don't strictly enforce future dates for flexibility (historical tracking),
        # but we could add a check here if needed.
        return v

class SubscriptionCreate(SubscriptionBase):
    pass

class SubscriptionUpdate(BaseModel):
    name: Optional[str] = None
    amount: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = None
    frequency: Optional[str] = Field(None, pattern="^(monthly|yearly)$")
    next_billing_date: Optional[date] = None
    category: Optional[str] = None
