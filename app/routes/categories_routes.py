from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.category import category
from app.schemas.category_schema import categoryCreateschema,categoryResponseSchema

from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=categoryResponseSchema)
def create_category(category_data: categoryCreateschema, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    
    existing = db.query(category).filter(category.name == category_data.name).first()
    if existing:
        raise HTTPException(status_code=400,detail="Category with this name already exists.")
    
    new_category = category(name=category_data.name, user_id=current_user.id)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    
    return new_category

@router.get("/", response_model=list[categoryResponseSchema])
def list_categories(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    categories = db.query(category).filter(category.user_id == current_user.id).all()
    return categories