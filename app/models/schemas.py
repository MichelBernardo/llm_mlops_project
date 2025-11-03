from pydantic import BaseModel, ConfigDict
import uuid


# --- Schemas for classification step ---
# What the user sends
class ClassifyRequest(BaseModel):
    text:str


# What the API respondes with
class ClassifyResponse(BaseModel):
    log_id: uuid.UUID
    classification: str
    confidence: float

    model_config = ConfigDict(from_attributes=True)


# --- Schemas for Feedback step ---
class FeedbackRequest(BaseModel):
    log_id: uuid.UUID
    correct_label: str


class FeedbackResponse(BaseModel):
    message: str
    log_id: uuid.UUID
    status: str