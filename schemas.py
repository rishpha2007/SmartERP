from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
class UserLogin(BaseModel):
    email: EmailStr
    password: str
class CustomerCreate(BaseModel):
    customer_name: str
    mobile: str
    address: str
    outstanding_balance: int = 0


class CustomerResponse(CustomerCreate):
    id: int

    class Config:
        from_attributes = True
class CustomerUpdate(BaseModel):
    customer_name: str
    mobile: str
    address: str
    outstanding_balance: int
class SupplierCreate(BaseModel):
    supplier_name: str
    mobile: str
    address: str
    company: str


class SupplierUpdate(BaseModel):
    supplier_name: str
    mobile: str
    address: str
    company: str
class ProductCreate(BaseModel):
    product_name: str
    category: str
    price: float
    quantity: int


class ProductUpdate(BaseModel):
    product_name: str
    category: str
    price: float
    quantity: int
class InventoryCreate(BaseModel):
    product_name: str
    quantity: int
    location: str


class InventoryUpdate(BaseModel):
    product_name: str
    quantity: int
    location: str
class PurchaseCreate(BaseModel):
    supplier_name: str
    product_name: str
    quantity: int
    price: float


class PurchaseUpdate(BaseModel):
    supplier_name: str
    product_name: str
    quantity: int
    price: float
class SaleCreate(BaseModel):
    customer_name: str
    product_name: str
    quantity: int
    total_amount: int


class SaleUpdate(BaseModel):
    customer_name: str
    product_name: str
    quantity: int
    total_amount: int
class PurchaseCreate(BaseModel):
    supplier_name: str
    product_name: str
    quantity: int
    price: float


class PurchaseUpdate(BaseModel):
    supplier_name: str
    product_name: str
    quantity: int
    price: float