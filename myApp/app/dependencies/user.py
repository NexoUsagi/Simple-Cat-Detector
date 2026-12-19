from fastapi import Depends

from app.dependencies.database import get_db

def get_user(db: str=Depends(get_db)):
    return {
        "nickname": "user",
        "database": db
    }