from app.db import create_db_and_tables, engine
from app.models import DailyWork
from sqlmodel import Session
from datetime import datetime, timedelta
import random

create_db_and_tables()
areas = ["North", "South", "East", "West", "Central"]
start = datetime.utcnow().date() - timedelta(days=90)

with Session(engine) as session:
    for i in range(60):
        d = start + timedelta(days=i)
        entry = DailyWork(
            date=d.isoformat(),
            delivered=random.randint(20, 200),
            returned=random.randint(0, 10),
            area=random.choice(areas),
            rate=1.8,
            comment="seed",
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        session.add(entry)
    session.commit()
print("Seed data inserted")
