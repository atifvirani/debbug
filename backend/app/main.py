from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.routers import services, staff, customers

# 1. Create Database Tables (The "Ghost Database" Fix)
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.salon_name)

# 2. CORS (Allow React to talk to Python)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Register Routers
app.include_router(services.router, prefix="/api", tags=["Services"])
app.include_router(staff.router, prefix="/api", tags=["Staff"])
app.include_router(customers.router, prefix="/api", tags=["Customers"])

@app.get("/")
def read_root():
    return {"status": "online", "salon": settings.salon_name}