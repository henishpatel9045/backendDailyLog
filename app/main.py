from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session
from typing import List, Optional
from datetime import datetime

from .db import create_db_and_tables, get_session
from .models import DailyWork
from .schemas import DailyWorkCreate, DailyWorkRead, DailyWorkUpdate
from . import crud

app = FastAPI(title="Daily Work API")

# Allow frontend dev server by default
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Create
@app.post("/entries/", response_model=DailyWorkRead, status_code=status.HTTP_201_CREATED)
def create_entry(entry_in: DailyWorkCreate, session: Session = Depends(get_session)):
    # basic validation
    if entry_in.delivered < 0 or entry_in.returned < 0:
        raise HTTPException(status_code=400, detail="delivered and returned must be non-negative")
    if entry_in.rate is not None and entry_in.rate <= 0:
        raise HTTPException(status_code=400, detail="rate must be positive")
    # further validation of date format is lightweight here
    try:
        datetime.fromisoformat(entry_in.date)
    except Exception:
        raise HTTPException(status_code=400, detail="date must be ISO format YYYY-MM-DD")
    entry = crud.create_entry(session, entry_in)
    return entry

# List with filters
@app.get("/entries/", response_model=List[DailyWorkRead])
def list_entries(area: Optional[str] = None, date_from: Optional[str] = None, date_to: Optional[str] = None, session: Session = Depends(get_session)):
    results = crud.list_entries(session, area=area, date_from=date_from, date_to=date_to)
    return results

# Get single
@app.get("/entries/{entry_id}", response_model=DailyWorkRead)
def get_entry(entry_id: int, session: Session = Depends(get_session)):
    entry = crud.get_entry(session, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    return entry

# Put (replace)
@app.put("/entries/{entry_id}", response_model=DailyWorkRead)
def replace_entry(entry_id: int, entry_in: DailyWorkCreate, session: Session = Depends(get_session)):
    entry = crud.get_entry(session, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    # validations
    if entry_in.delivered < 0 or entry_in.returned < 0:
        raise HTTPException(status_code=400, detail="delivered and returned must be non-negative")
    if entry_in.rate is not None and entry_in.rate <= 0:
        raise HTTPException(status_code=400, detail="rate must be positive")
    try:
        datetime.fromisoformat(entry_in.date)
    except Exception:
        raise HTTPException(status_code=400, detail="date must be ISO format YYYY-MM-DD")
    entry = crud.replace_entry(session, entry, entry_in)
    return entry

# Patch (partial update)
@app.patch("/entries/{entry_id}", response_model=DailyWorkRead)
def update_entry(entry_id: int, entry_in: DailyWorkUpdate, session: Session = Depends(get_session)):
    entry = crud.get_entry(session, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    # validate if present
    data = entry_in.dict(exclude_unset=True)
    if "delivered" in data and data["delivered"] < 0:
        raise HTTPException(status_code=400, detail="delivered must be non-negative")
    if "returned" in data and data["returned"] < 0:
        raise HTTPException(status_code=400, detail="returned must be non-negative")
    if "rate" in data and data["rate"] is not None and data["rate"] <= 0:
        raise HTTPException(status_code=400, detail="rate must be positive")
    if "date" in data:
        try:
            datetime.fromisoformat(data["date"])
        except Exception:
            raise HTTPException(status_code=400, detail="date must be ISO format YYYY-MM-DD")
    updated = crud.update_entry(session, entry, entry_in)
    return updated

# Delete
@app.delete("/entries/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_entry(entry_id: int, session: Session = Depends(get_session)):
    entry = crud.get_entry(session, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    crud.delete_entry(session, entry)
    return None
