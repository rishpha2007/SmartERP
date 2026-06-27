from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Supplier
from schemas import SupplierCreate, SupplierUpdate

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"]
)


@router.get("/")
def supplier_home():
    return {"message": "Supplier Module Working"}


@router.post("/add")
def add_supplier(
    supplier: SupplierCreate,
    db: Session = Depends(get_db)
):
    new_supplier = Supplier(
        supplier_name=supplier.supplier_name,
        mobile=supplier.mobile,
        address=supplier.address,
        company=supplier.company
    )

    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)

    return {
        "message": "Supplier Added Successfully",
        "supplier": new_supplier
    }


@router.get("/all")
def get_all_suppliers(
    db: Session = Depends(get_db)
):
    suppliers = db.query(Supplier).all()

    return {
        "total_suppliers": len(suppliers),
        "suppliers": suppliers
    }


@router.get("/{supplier_id}")
def get_supplier(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if not supplier:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    return supplier


@router.put("/{supplier_id}")
def update_supplier(
    supplier_id: int,
    supplier: SupplierUpdate,
    db: Session = Depends(get_db)
):
    db_supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if not db_supplier:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    db_supplier.supplier_name = supplier.supplier_name
    db_supplier.mobile = supplier.mobile
    db_supplier.address = supplier.address
    db_supplier.company = supplier.company

    db.commit()
    db.refresh(db_supplier)

    return {
        "message": "Supplier Updated Successfully",
        "supplier": db_supplier
    }


@router.delete("/{supplier_id}")
def delete_supplier(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if not supplier:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    db.delete(supplier)
    db.commit()

    return {
        "message": "Supplier Deleted Successfully"
    }