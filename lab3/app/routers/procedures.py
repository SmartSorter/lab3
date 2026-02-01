from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from ..database import get_db
from .. import models

router = APIRouter(prefix="/procedures", tags=["Procedures"])

@router.post("/departments", status_code=201)
def add_department(dept: models.DepartmentCreate, db: Session = Depends(get_db)):

    try:
       
        query = text("EXEC usp_insert_department :dept_id, :name, :info")
        db.execute(query, {"dept_id": dept.DEPT_ID, "name": dept.NAME, "info": dept.INFO})
        db.commit()
        return {"message": "Department added successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/sales")
def add_sale(sale: models.SaleCreate, db: Session = Depends(get_db)):
   
    try:
       
        query = text("EXEC usr_ins_sale :good_id, :check_no, :quantity")
        db.execute(query, {"good_id": sale.GOOD_ID, "check_no": sale.CHECK_NO, "quantity": sale.QUANTITY})
        db.commit()
        return {"message": "Sale processed successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/departments/{dept_id}/update-info")
def update_department_info(dept_id: float, db: Session = Depends(get_db)):
    try:
        query = text("EXEC usp_update_department_info :dept_id")
        db.execute(query, {"dept_id": dept_id})
        db.commit()
        return {"message": "Department info updated"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
