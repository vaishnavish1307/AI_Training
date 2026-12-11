from fastapi import FastAPI, HTTPException
#from sqlalchemy.exc import IntergrityError

from config.database import Base, engine, SessionLocal
from models.customer_models import Customer

from schemas.customer_schema import(
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from services import customer_services as service
app=FastAPI(
    title="Coforge Customer Managementn API",
    version="1.0.0"
)




Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message":"Welcome to Coforge Customer Management API"}

@app.get("/customers",response_model=list[CustomerResponse])
def GetAllCustomers():
   

    db=SessionLocal()

    try:
        customers=service.GetAllCustomers(db)
      
        return customers

    finally:
        db.close()

    