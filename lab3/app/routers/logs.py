from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from ..database import get_db
from .. import models

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.get("/weekend-goods", response_model=List[models.GoodsWeekendLog])
def get_goods_weekend_logs(db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM GoodsWeekendLogs")
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sales", response_model=List[models.SalesLog])
def get_sales_logs(db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM SalesLogs")
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
