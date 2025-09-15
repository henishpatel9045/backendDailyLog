from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class DailyWork(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    date: str  # ISO date (YYYY-MM-DD)
    delivered: int = Field(default=0, ge=0)
    returned: int = Field(default=0, ge=0)
    area: str
    rate: float = Field(default=1.8, gt=0)
    comment: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
