from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.session import Base

# Enums to match your Frontend Logic
class ServiceCategory(str, enum.Enum):
    HAIR = "Hair"
    NAILS = "Nails"
    FACIAL = "Facial"
    MASSAGE = "Massage"
    WAXING = "Waxing"
    AESTHETICS = "Aesthetics" # Added for Phase 6

class ChairStatus(str, enum.Enum):
    EMPTY = "empty"
    OCCUPIED = "occupied"
    COMPLETED = "completed"

class Service(Base):
    __tablename__ = "services"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(String) # We store the enum value as string
    price = Column(Float)
    product_cost = Column(Float) # Crucial for Profit Calc
    duration_min = Column(Integer)
    is_active = Column(Boolean, default=True)

class Staff(Base):
    __tablename__ = "staff"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    role = Column(String) # e.g. "Senior Stylist"
    phone = Column(String)
    is_active = Column(Boolean, default=True)

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, unique=True, index=True)
    email = Column(String, nullable=True)
    total_visits = Column(Integer, default=0)
    total_spend = Column(Float, default=0.0)
    is_vip = Column(Boolean, default=False) # For the VIP badge

class ChairSession(Base):
    __tablename__ = "chair_sessions"
    id = Column(Integer, primary_key=True, index=True)
    chair_number = Column(Integer, index=True) # 1 to 8
    status = Column(String, default=ChairStatus.EMPTY) 
    start_time = Column(DateTime, nullable=True)
    
    # Relationships (Wiring)
    staff_id = Column(Integer, ForeignKey("staff.id"), nullable=True)
    service_id = Column(Integer, ForeignKey("services.id"), nullable=True)
    customer_name = Column(String, nullable=True) # Quick reference