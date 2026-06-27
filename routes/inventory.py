from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Inventory
from schemas import InventoryCreate, InventoryUpdate

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.get("/")
def inventory_home():
    return {
        "message": "Inventory Module Working"
    }


@router.post("/add")
def add_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):

    new_inventory = Inventory(
        product_name=inventory.product_name,
        quantity=inventory.quantity,
        location=inventory.location
    )

    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)

    return {
        "message": "Inventory Added Successfully",
        "inventory": new_inventory
    }
@router.get("/all")
def get_all_inventory(
    db: Session = Depends(get_db)
):

    inventory = db.query(Inventory).all()

    return {
        "total_items": len(inventory),
        "inventory": inventory
    }
@router.get("/{inventory_id}")
def get_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):

    inventory = db.query(Inventory).filter(
        Inventory.id == inventory_id
    ).first()

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory Not Found"
        )

    return inventory
@router.put("/{inventory_id}")
def update_inventory(
    inventory_id: int,
    updated_inventory: InventoryUpdate,
    db: Session = Depends(get_db)
):

    inventory = db.query(Inventory).filter(
        Inventory.id == inventory_id
    ).first()

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory Not Found"
        )

    inventory.product_name = updated_inventory.product_name
    inventory.quantity = updated_inventory.quantity
    inventory.location = updated_inventory.location

    db.commit()
    db.refresh(inventory)

    return {
        "message": "Inventory Updated Successfully",
        "inventory": inventory
    }
@router.delete("/{inventory_id}")
def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):

    inventory = db.query(Inventory).filter(
        Inventory.id == inventory_id
    ).first()

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory Not Found"
        )

    db.delete(inventory)
    db.commit()

    return {
        "message": "Inventory Deleted Successfully"
    }