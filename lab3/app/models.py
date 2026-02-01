from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date


class DepartmentBase(BaseModel):
    DEPT_ID: float
    NAME: Optional[str] = None
    INFO: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(BaseModel):
    NAME: Optional[str] = None
    INFO: Optional[str] = None

class Department(DepartmentBase):
    class Config:
        from_attributes = True


class GoodBase(BaseModel):
    GOOD_ID: int
    NAME: Optional[str] = None
    PRICE: Optional[float] = None
    QUANTITY: Optional[int] = None
    PRODUCER: Optional[str] = None
    DEPT_ID: Optional[float] = None
    DESCRIPTION: Optional[str] = None

class GoodCreate(GoodBase):
    pass

class GoodUpdate(BaseModel):
    NAME: Optional[str] = None
    PRICE: Optional[float] = None
    QUANTITY: Optional[int] = None
    PRODUCER: Optional[str] = None
    DEPT_ID: Optional[float] = None
    DESCRIPTION: Optional[str] = None

class Good(GoodBase):
    DEPT_NAME: Optional[str] = None # For joined view
    TOTAL_SALES: Optional[int] = None # For joined view
    class Config:
        from_attributes = True


class SaleBase(BaseModel):
    SALE_ID: Optional[int] = None
    CHECK_NO: int
    GOOD_ID: int
    DATE_SALE: Optional[date] = None
    QUANTITY: Optional[int] = None

class SaleCreate(BaseModel):
    CHECK_NO: int
    GOOD_ID: int
    QUANTITY: int

class SaleUpdate(BaseModel):
    CHECK_NO: Optional[int] = None
    GOOD_ID: Optional[int] = None
    DATE_SALE: Optional[date] = None
    QUANTITY: Optional[int] = None

class Sale(SaleBase):
    class Config:
        from_attributes = True


class WorkerBase(BaseModel):
    WORKERS_ID: int
    NAME: Optional[str] = None
    ADDRESS: Optional[str] = None
    DEPT_ID: Optional[float] = None
    INFORMATION: Optional[str] = None

class WorkerCreate(WorkerBase):
    pass

class WorkerUpdate(BaseModel):
    NAME: Optional[str] = None
    ADDRESS: Optional[str] = None
    DEPT_ID: Optional[float] = None
    INFORMATION: Optional[str] = None

class Worker(WorkerBase):
    class Config:
        from_attributes = True


class GoodsWeekendLog(BaseModel):
    LogID: int
    AttemptDate: datetime
    Operation: str

    class Config:
        from_attributes = True

class SalesLog(BaseModel):
    Id: int
    SaleId: int
    ModifyDate: datetime

    class Config:
        from_attributes = True


class SalesCopyBase(BaseModel):
    Sale_ID: int
    Check_No: int
    Good_ID: int
    Summa: float

class SalesCopyCreate(SalesCopyBase):
    pass

class SalesCopyUpdate(BaseModel):
    Check_No: Optional[int] = None
    Good_ID: Optional[int] = None
    Summa: Optional[float] = None

class SalesCopy(SalesCopyBase):
    class Config:
        from_attributes = True
