from fastapi import FastAPI, HTTPException
from database import engine, Base, SessionLocal
from models.customer import Customer
from services.ingestion import fetch_all_customers

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/api/ingest")
def ingest_data():

    db = SessionLocal()

    customers = fetch_all_customers()

    count = 0

    for c in customers:

        existing = db.get(
            Customer,
            c["customer_id"]
        )

        if existing:

            for key, value in c.items():
                setattr(existing, key, value)

        else:

            new_customer = Customer(**c)
            db.add(new_customer)

        count += 1

    db.commit()

    return {
        "status": "success",
        "records_processed": count
    }


@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):

    db = SessionLocal()

    offset = (page - 1) * limit

    customers = db.query(Customer)\
        .offset(offset)\
        .limit(limit)\
        .all()

    return customers


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):

    db = SessionLocal()

    customer = db.get(
        Customer,
        customer_id
    )

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer