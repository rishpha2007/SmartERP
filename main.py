from fastapi import FastAPI

from database import engine
from models import Base

# Authentication
from routes.auth import router as auth_router

# Customers
from routes.customers import router as customer_router

# Suppliers
from routes.suppliers import router as supplier_router

# Products
from routes.product import router as product_router

# Inventory
from routes.inventory import router as inventory_router

# Purchase
from routes.purchase import router as purchase_router

from routes.sales import router as sales_router



# Create all database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="SmartERP API",
    version="1.0",
    description="SmartERP Backend using FastAPI"
)

# Include Routers
app.include_router(auth_router)
app.include_router(customer_router)
app.include_router(supplier_router)
app.include_router(product_router)
app.include_router(inventory_router)
app.include_router(purchase_router)
app.include_router(sales_router)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to SmartERP API"
    }