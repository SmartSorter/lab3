from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from ..database import get_db
from .. import models
from datetime import date

router = APIRouter()



@router.get("/goods", response_model=List[models.Good])
def get_goods(db: Session = Depends(get_db)):
    try:
        query = text("""
            SELECT g.GOOD_ID, g.NAME, g.PRICE, g.QUANTITY, g.PRODUCER, g.DESCRIPTION, g.DEPT_ID,
                   d.NAME as DEPT_NAME, COUNT(s.SALE_ID) as TOTAL_SALES
            FROM Goods g
            LEFT JOIN Departments d ON g.DEPT_ID = d.DEPT_ID
            LEFT JOIN Sales s ON g.GOOD_ID = s.GOOD_ID
            GROUP BY g.GOOD_ID, g.NAME, g.PRICE, g.QUANTITY, g.PRODUCER, g.DESCRIPTION, g.DEPT_ID, d.NAME
        """)
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/goods/{good_id}", response_model=models.Good)
def get_good(good_id: int, db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Goods WHERE GOOD_ID = :id")
        result = db.execute(query, {"id": good_id}).fetchone()
        if not result:
            raise HTTPException(status_code=404, detail="Good not found")
        return dict(result._mapping)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/goods", status_code=status.HTTP_201_CREATED)
def create_good(good: models.GoodCreate, db: Session = Depends(get_db)):
    try:
        query = text("""
            INSERT INTO Goods (GOOD_ID, NAME, PRICE, QUANTITY, PRODUCER, DEPT_ID, DESCRIPTION)
            VALUES (:id, :name, :price, :qty, :prod, :dept, :desc)
        """)
        db.execute(query, {
            "id": good.GOOD_ID, "name": good.NAME, "price": good.PRICE,
            "qty": good.QUANTITY, "prod": good.PRODUCER, "dept": good.DEPT_ID, "desc": good.DESCRIPTION
        })
        db.commit()
        return good
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/goods/{good_id}")
def update_good(good_id: int, good: models.GoodUpdate, db: Session = Depends(get_db)):
    try:

        update_fields = []
        params = {"id": good_id}
        if good.NAME is not None:
            update_fields.append("NAME = :name")
            params["name"] = good.NAME
        if good.PRICE is not None:
            update_fields.append("PRICE = :price")
            params["price"] = good.PRICE
        if good.QUANTITY is not None:
            update_fields.append("QUANTITY = :qty")
            params["qty"] = good.QUANTITY
        if good.PRODUCER is not None:
            update_fields.append("PRODUCER = :prod")
            params["prod"] = good.PRODUCER
        if good.DEPT_ID is not None:
            update_fields.append("DEPT_ID = :dept")
            params["dept"] = good.DEPT_ID
        if good.DESCRIPTION is not None:
            update_fields.append("DESCRIPTION = :desc")
            params["desc"] = good.DESCRIPTION
            
        if not update_fields:
            raise HTTPException(status_code=400, detail="No fields to update")
            
        query_str = f"UPDATE Goods SET {', '.join(update_fields)} WHERE GOOD_ID = :id"
        db.execute(text(query_str), params)
        db.commit()
        return {"message": "Good updated successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/goods/{good_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_good(good_id: int, db: Session = Depends(get_db)):
    try:
        db.execute(text("DELETE FROM Goods WHERE GOOD_ID = :id"), {"id": good_id})
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))




@router.get("/departments", response_model=List[models.Department])
def get_departments(db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Departments")
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/departments/{dept_id}", response_model=models.Department)
def get_department(dept_id: float, db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Departments WHERE DEPT_ID = :id")
        result = db.execute(query, {"id": dept_id}).fetchone()
        if not result:
            raise HTTPException(status_code=404, detail="Department not found")
        return dict(result._mapping)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/departments", status_code=status.HTTP_201_CREATED)
def create_department(dept: models.DepartmentCreate, db: Session = Depends(get_db)):
    try:
        query = text("INSERT INTO Departments (DEPT_ID, NAME, INFO) VALUES (:id, :name, :info)")
        db.execute(query, {"id": dept.DEPT_ID, "name": dept.NAME, "info": dept.INFO})
        db.commit()
        return dept
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/departments/{dept_id}")
def update_department(dept_id: float, dept: models.DepartmentUpdate, db: Session = Depends(get_db)):
    try:
        update_fields = []
        params = {"id": dept_id}
        if dept.NAME is not None:
            update_fields.append("NAME = :name")
            params["name"] = dept.NAME
        if dept.INFO is not None:
            update_fields.append("INFO = :info")
            params["info"] = dept.INFO
            
        if not update_fields:
             raise HTTPException(status_code=400, detail="No fields to update")

        query_str = f"UPDATE Departments SET {', '.join(update_fields)} WHERE DEPT_ID = :id"
        db.execute(text(query_str), params)
        db.commit()
        return {"message": "Department updated successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/departments/{dept_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(dept_id: float, db: Session = Depends(get_db)):
    try:
        db.execute(text("DELETE FROM Departments WHERE DEPT_ID = :id"), {"id": dept_id})
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))




@router.get("/workers", response_model=List[models.Worker])
def get_workers(db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Workers")
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/workers/{worker_id}", response_model=models.Worker)
def get_worker(worker_id: int, db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Workers WHERE WORKERS_ID = :id")
        result = db.execute(query, {"id": worker_id}).fetchone()
        if not result:
            raise HTTPException(status_code=404, detail="Worker not found")
        return dict(result._mapping)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/workers", status_code=status.HTTP_201_CREATED)
def create_worker(worker: models.WorkerCreate, db: Session = Depends(get_db)):
    try:
        query = text("""
            INSERT INTO Workers (WORKERS_ID, NAME, ADDRESS, DEPT_ID, INFORMATION)
            VALUES (:id, :name, :addr, :dept, :info)
        """)
        db.execute(query, {
            "id": worker.WORKERS_ID, "name": worker.NAME, "addr": worker.ADDRESS,
            "dept": worker.DEPT_ID, "info": worker.INFORMATION
        })
        db.commit()
        return worker
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/workers/{worker_id}")
def update_worker(worker_id: int, worker: models.WorkerUpdate, db: Session = Depends(get_db)):
    try:
        update_fields = []
        params = {"id": worker_id}
        if worker.NAME is not None:
             update_fields.append("NAME = :name")
             params["name"] = worker.NAME
        if worker.ADDRESS is not None:
             update_fields.append("ADDRESS = :addr")
             params["addr"] = worker.ADDRESS
        if worker.DEPT_ID is not None:
             update_fields.append("DEPT_ID = :dept")
             params["dept"] = worker.DEPT_ID
        if worker.INFORMATION is not None:
             update_fields.append("INFORMATION = :info")
             params["info"] = worker.INFORMATION
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No fields to update")

        query_str = f"UPDATE Workers SET {', '.join(update_fields)} WHERE WORKERS_ID = :id"
        db.execute(text(query_str), params)
        db.commit()
        return {"message": "Worker updated successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/workers/{worker_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_worker(worker_id: int, db: Session = Depends(get_db)):
    try:
        db.execute(text("DELETE FROM Workers WHERE WORKERS_ID = :id"), {"id": worker_id})
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))




@router.get("/sales", response_model=List[models.Sale])
def get_sales(db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Sales")
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sales/{sale_id}", response_model=models.Sale)
def get_sale(sale_id: int, db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Sales WHERE SALE_ID = :id")
        result = db.execute(query, {"id": sale_id}).fetchone()
        if not result:
            raise HTTPException(status_code=404, detail="Sale not found")
        return dict(result._mapping)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sales", status_code=status.HTTP_201_CREATED)
def create_sale(sale: models.SaleCreate, db: Session = Depends(get_db)):
    try:
      
        query = text("""
            INSERT INTO Sales (SALE_ID, CHECK_NO, GOOD_ID, DATE_SALE, QUANTITY)
            VALUES ((SELECT ISNULL(MAX(SALE_ID), 0) + 1 FROM Sales), :check, :good, :date, :qty)
        """)
        db.execute(query, {
            "check": sale.CHECK_NO, "good": sale.GOOD_ID,
            "date": date.today(), "qty": sale.QUANTITY
        })
        db.commit()
        return {"message": "Sale created"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/sales/{sale_id}")
def update_sale(sale_id: int, sale: models.SaleUpdate, db: Session = Depends(get_db)):
    try:
        update_fields = []
        params = {"id": sale_id}
        if sale.CHECK_NO is not None:
             update_fields.append("CHECK_NO = :check")
             params["check"] = sale.CHECK_NO
        if sale.GOOD_ID is not None:
             update_fields.append("GOOD_ID = :good")
             params["good"] = sale.GOOD_ID
        if sale.DATE_SALE is not None:
             update_fields.append("DATE_SALE = :date")
             params["date"] = sale.DATE_SALE
        if sale.QUANTITY is not None:
             update_fields.append("QUANTITY = :qty")
             params["qty"] = sale.QUANTITY
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No fields to update")

        query_str = f"UPDATE Sales SET {', '.join(update_fields)} WHERE SALE_ID = :id"
        db.execute(text(query_str), params)
        db.commit()
        return {"message": "Sale updated successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/sales/{sale_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sale(sale_id: int, db: Session = Depends(get_db)):
    try:
        db.execute(text("DELETE FROM Sales WHERE SALE_ID = :id"), {"id": sale_id})
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))




@router.get("/sales-copy", response_model=List[models.SalesCopy])
def get_sales_copy(db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM Sales_Copy")
        result = db.execute(query).fetchall()
        return [dict(row._mapping) for row in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sales-copy", status_code=status.HTTP_201_CREATED)
def create_sales_copy(sc: models.SalesCopyCreate, db: Session = Depends(get_db)):
    try:
        query = text("""
            INSERT INTO Sales_Copy (Sale_ID, Check_No, Good_ID, Summa)
            VALUES (:sid, :check, :gid, :summa)
        """)
        db.execute(query, {
            "sid": sc.Sale_ID, "check": sc.Check_No,
            "gid": sc.Good_ID, "summa": sc.Summa
        })
        db.commit()
        return sc
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/sales-copy/{sale_id}")
def update_sales_copy(sale_id: int, sc: models.SalesCopyUpdate, db: Session = Depends(get_db)):
    try:
        update_fields = []
        params = {"sid": sale_id}
        if sc.Check_No is not None:
             update_fields.append("Check_No = :check")
             params["check"] = sc.Check_No
        if sc.Good_ID is not None:
             update_fields.append("Good_ID = :gid")
             params["gid"] = sc.Good_ID
        if sc.Summa is not None:
             update_fields.append("Summa = :summa")
             params["summa"] = sc.Summa
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No fields to update")

        query_str = f"UPDATE Sales_Copy SET {', '.join(update_fields)} WHERE Sale_ID = :sid"
        db.execute(text(query_str), params)
        db.commit()
        return {"message": "Sales_Copy updated successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/sales-copy/{sale_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sales_copy(sale_id: int, db: Session = Depends(get_db)):
    try:
        db.execute(text("DELETE FROM Sales_Copy WHERE Sale_ID = :sid"), {"sid": sale_id})
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
