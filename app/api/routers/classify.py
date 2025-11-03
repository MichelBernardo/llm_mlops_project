from fastapi import APIRouter, Depends
from app.models import schemas
from app.services.classification_service import ClassificationService
from app.api.deps import get_classification_services


router = APIRouter()

@router.post("/classify", response_model=schemas.ClassifyResponse)
def classify_text(
    request_data: schemas.ClassifyRequest,
    service: ClassificationService = Depends(get_classification_services)
):
    """
    Receives a text and returns its classification (safe/unsafe). All ML and database logic is delegated to the service.
    """
    result = service.classify_and_log(text=request_data.text)
    return result