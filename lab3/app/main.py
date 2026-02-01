from fastapi import FastAPI
from .routers import general, procedures, functions, logs

app = FastAPI(title="Shop Database API", description="Lab 3 Database Application")

app.include_router(general.router, prefix="/api", tags=["General"])
app.include_router(procedures.router, prefix="/api", tags=["Procedures"])
app.include_router(functions.router, prefix="/api", tags=["Functions"])
app.include_router(logs.router, prefix="/api", tags=["Logs"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Shop API. Go to /docs for Swagger UI."}
