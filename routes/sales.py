from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Sale
from schemas import SaleCreate, SaleUpdate

router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)


@router.get("/")
def sales_home():
    return {
        "message": "Sales Module Working"
    }


@router.post("/add")
def add_sale(
    sale: SaleCreate,
    db: Session = Depends(get_db)
):
    new_sale = Sale(
        customer_name=sale.customer_name,
        product_name=sale.product_name,
        quantity=sale.quantity,
        total_amount=sale.total_amount
    )

    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)

    return {
        "message": "Sale Added Successfully",
        "sale": new_sale
    }


@router.get("/all")
def get_all_sales(db: Session = Depends(get_db)):

    sales = db.query(Sale).all()

    return {
        "total_sales": len(sales),
        "sales": sales
    }


@router.get("/{sale_id}")
def get_sale(
    sale_id: int,
    db: Session = Depends(get_db)
):

    sale = db.query(Sale).filter(
        Sale.id == sale_id
    ).first()

    if not sale:
        raise HTTPException(
            status_code=404,
            detail="Sale Not Found"
        )

    return sale


@router.put("/{sale_id}")
def update_sale(
    sale_id: int,
    updated_sale: SaleUpdate,
    db: Session = Depends(get_db)
):

    sale = db.query(Sale).filter(
        Sale.id == sale_id
    ).first()

    if not sale:
        raise HTTPException(
            status_code=404,
            detail="Sale Not Found"
        )

    sale.customer_name = updated_sale.customer_name
    sale.product_name = updated_sale.product_name
    sale.quantity = updated_sale.quantity
    sale.total_amount = updated_sale.total_amount

    db.commit()
    db.refresh(sale)

    return {
        "message": "Sale Updated Successfully",
        "sale": sale
    }


@router.delete("/{sale_id}")
def delete_sale(
    sale_id: int,
    db: Session = Depends(get_db)
):

    sale = db.query(Sale).filter(
        Sale.id == sale_id
    ).first()

    if not sale:
        raise HTTPException(
            status_code=404,
            detail="Sale Not Found"
        )

    db.delete(sale)
    db.commit()

    return {
        "message": "Sale Deleted Successfully"
    }