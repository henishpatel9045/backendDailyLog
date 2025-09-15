from fastapi import Depends
from .db import get_session

def get_db_session(session = Depends(get_session)):
    return session
