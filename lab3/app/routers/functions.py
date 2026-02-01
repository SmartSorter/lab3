from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from ..database import get_db
from .. import models
from typing import List

router = APIRouter(prefix="/functions", tags=["Functions"])

@router.get("/goods-count/less-than-avg")
def get_less_than_avg(db: Session = Depends(get_db)):

    try:

        query = text("SELECT dbo.LESS_THAN_AVG()")
        result = db.execute(query).scalar()
        return {"count": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/goods-count/cheaper-than/{price}")
def count_goods_cheaper_than(price: float, db: Session = Depends(get_db)):

    try:
        query = text("SELECT dbo.count_goods(:price)")
        result = db.execute(query, {"price": price}).scalar()
        return {"count": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sales/max-order/{product_name}")
def get_max_order_by_product(product_name: str, db: Session = Depends(get_db)):

    try:
        query = text("SELECT * FROM dbo.fn_max_order_by_product(:name)")
        result = db.execute(query, {"name": product_name}).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
