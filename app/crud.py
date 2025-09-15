from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
from .models import DailyWork
from .schemas import DailyWorkCreate, DailyWorkUpdate

def create_entry(session: Session, entry_in: DailyWorkCreate) -> DailyWork:
    entry = DailyWork(
        date=entry_in.date,
        delivered=entry_in.delivered,
        returned=entry_in.returned,
        area=entry_in.area,
        rate=entry_in.rate if entry_in.rate is not None else 1.8,
        comment=entry_in.comment,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry

def get_entry(session: Session, entry_id: int) -> Optional[DailyWork]:
    return session.get(DailyWork, entry_id)

def list_entries(session: Session, area: Optional[str]=None, date_from: Optional[str]=None, date_to: Optional[str]=None) -> List[DailyWork]:
    q = select(DailyWork)
    if area:
        q = q.where(DailyWork.area == area)
    if date_from:
        q = q.where(DailyWork.date >= date_from)
    if date_to:
        q = q.where(DailyWork.date <= date_to)
    return session.exec(q).all()

def update_entry(session: Session, entry: DailyWork, entry_in: DailyWorkUpdate) -> DailyWork:
    data = entry_in.dict(exclude_unset=True)
    for key, val in data.items():
        setattr(entry, key, val)
    entry.updated_at = datetime.utcnow()
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry

def replace_entry(session: Session, entry: DailyWork, entry_in: DailyWorkCreate) -> DailyWork:
    entry.date = entry_in.date
    entry.delivered = entry_in.delivered
    entry.returned = entry_in.returned
    entry.area = entry_in.area
    entry.rate = entry_in.rate if entry_in.rate is not None else 1.8
    entry.comment = entry_in.comment
    entry.updated_at = datetime.utcnow()
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry

def delete_entry(session: Session, entry: DailyWork):
    session.delete(entry)
    session.commit()
