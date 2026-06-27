from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Purchase
from schemas import PurchaseCreate, PurchaseUpdate

router = APIRouter(
    prefix="/purchase",
    tags=["Purchase"]
)


@router.get("/")
def purchase_home():
    return {
        "message": "Purchase Module Working"
    }


@router.post("/add")
def add_purchase(
    purchase: PurchaseCreate,
    db: Session = Depends(get_db)
):

    total = purchase.quantity * purchase.price

    new_purchase = Purchase(
        supplier_name=purchase.supplier_name,
        product_name=purchase.product_name,
        quantity=purchase.quantity,
        price=purchase.price,
        total=total
    )

    db.add(new_purchase)
    db.commit()
    db.refresh(new_purchase)

    return {
        "message": "Purchase Added Successfully",
        "purchase": new_purchase
    }


@router.get("/all")
def get_all_purchases(
    db: Session = Depends(get_db)
):

    purchases = db.query(Purchase).all()

    return {
        "total_purchases": len(purchases),
        "purchases": purchases
    }


@router.get("/{purchase_id}")
def get_purchase(
    purchase_id: int,
    db: Session = Depends(get_db)
):

    purchase = db.query(Purchase).filter(
        Purchase.id == purchase_id
    ).first()

    if not purchase:
        raise HTTPException(
            status_code=404,
            detail="Purchase Not Found"
        )

    return purchase


@router.put("/{purchase_id}")
def update_purchase(
    purchase_id: int,
    updated_purchase: PurchaseUpdate,
    db: Session = Depends(get_db)
):

    purchase = db.query(Purchase).filter(
        Purchase.id == purchase_id
    ).first()

    if not purchase:
        raise HTTPException(
            status_code=404,
            detail="Purchase Not Found"
        )

    purchase.supplier_name = updated_purchase.supplier_name
    purchase.product_name = updated_purchase.product_name
    purchase.quantity = updated_purchase.quantity
    purchase.price = updated_purchase.price
    purchase.total = (
        updated_purchase.quantity *
        updated_purchase.price
    )

    db.commit()
    db.refresh(purchase)

    return {
        "message": "Purchase Updated Successfully",
        "purchase": purchase
    }


@router.delete("/{purchase_id}")
def delete_purchase(
    purchase_id: int,
    db: Session = Depends(get_db)
):

    purchase = db.query(Purchase).filter(
        Purchase.id == purchase_id
    ).first()

    if not purchase:
        raise HTTPException(
            status_code=404,
            detail="Purchase Not Found"
        )

    db.delete(purchase)
    db.commit()

    return {
        "message": "Purchase Deleted Successfully"
    }