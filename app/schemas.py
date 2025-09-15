from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class DailyWorkCreate(SQLModel):
    date: str
    delivered: int = Field(ge=0)
    returned: int = Field(ge=0)
    area: str
    rate: Optional[float] = 1.8
    comment: Optional[str] = None

class DailyWorkRead(SQLModel):
    id: int
    date: str
    delivered: int
    returned: int
    area: str
    rate: float
    comment: Optional[str]
    created_at: datetime
    updated_at: datetime

class DailyWorkUpdate(SQLModel):
    date: Optional[str] = None
    delivered: Optional[int] = Field(default=None, ge=0)
    returned: Optional[int] = Field(default=None, ge=0)
    area: Optional[str] = None
    rate: Optional[float] = Field(default=None, gt=0)
    comment: Optional[str] = None
