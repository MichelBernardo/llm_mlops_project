from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.classification_service import ClassificationService
from fastapi import Depends


# This is the function that the route will call via "Depends"
def get_classification_services(db: Session = Depends(get_db)) -> ClassificationService:
    """
    Builds and serves a service instance with an injected database session.
    """
    return ClassificationService(db=db)