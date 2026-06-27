from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Customer
from schemas import CustomerCreate, CustomerUpdate
router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.get("/")
def customer_home():
    return {
        "message": "Customer Module Working"
    }


@router.post("/add")
def add_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):

    new_customer = Customer(
        customer_name=customer.customer_name,
        mobile=customer.mobile,
        address=customer.address,
        outstanding_balance=customer.outstanding_balance
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return {
        "message": "Customer Added Successfully",
        "customer": new_customer
    }
@router.get("/all")
def get_all_customers(
    db: Session = Depends(get_db)
):
    customers = db.query(Customer).all()

    return {
        "total_customers": len(customers),
        "customers": customers
    }
@router.get("/{customer_id}")
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer
@router.put("/{customer_id}")
def update_customer(
    customer_id: int,
    customer: CustomerUpdate,
    db: Session = Depends(get_db)
):

    db_customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not db_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db_customer.customer_name = customer.customer_name
    db_customer.mobile = customer.mobile
    db_customer.address = customer.address
    db_customer.outstanding_balance = customer.outstanding_balance

    db.commit()
    db.refresh(db_customer)

    return {
        "message": "Customer Updated Successfully",
        "customer": db_customer
    }
@router.delete("/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db.delete(customer)
    db.commit()

    return {
        "message": "Customer Deleted Successfully"
    }