from fastapi import FastAPI
from app.database import Base, engine

from app.models.user import User
from app.models.category import category
from app.models.transaction import Transaction
from app.routes.categories_routes import router as categories_router
from app.routes.transaction_routes import router as transaction_router
from app.routes.auth_routes import router as auth_router
from app.routes.analytics_routes import router as analytics_router


app = FastAPI(title="Expense Tracker API")
app.include_router(categories_router)
app.include_router(transaction_router)
app.include_router(auth_router)
app.include_router(analytics_router)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Expense Tracker API running ✅"}
