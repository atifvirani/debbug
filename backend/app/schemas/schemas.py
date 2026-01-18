from pydantic import BaseModel, field_validator
from typing import Optional, List
from datetime import datetime

# --- Shared Properties ---
class ServiceBase(BaseModel):
    name: str
    category: str
    price: float
    product_cost: float
    duration_min: int

    @field_validator('price', 'product_cost')
    def non_negative(cls, v):
        if v < 0:
            raise ValueError('must be positive')
        return v

class StaffBase(BaseModel):
    name: str
    role: str
    phone: str

class CustomerBase(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None

# --- API Models (Reading/Writing) ---

# Service
class ServiceCreate(ServiceBase):
    pass

class ServiceResponse(ServiceBase):
    id: int
    is_active: bool
    class Config:
        from_attributes = True

# Staff
class StaffCreate(StaffBase):
    pass

class StaffResponse(StaffBase):
    id: int
    is_active: bool
    class Config:
        from_attributes = True

# Customer
class CustomerCreate(CustomerBase):
    pass

class CustomerResponse(CustomerBase):
    id: int
    total_visits: int
    total_spend: float
    is_vip: bool
    class Config:
        from_attributes = True