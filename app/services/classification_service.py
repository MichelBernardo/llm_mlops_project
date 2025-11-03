from sqlalchemy.orm import Session
from app.db.repository import LogRepository
from transformers import pipeline
import logging


# Sets up a logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClassificationService:
    _model_pipeline = None

    def __init__(self, db: Session):
        self.db_session = db
        self.log_repository = LogRepository(db)

        if ClassificationService._model_pipeline is None:
            logger.info('Loading the ML model for first time ...')

            ClassificationService._model_pipeline = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english"
            )
            logger.info("ML model loaded.")

    def classify_and_log(self, text: str) -> dict:
        """
        Performs the sorting, saves it to the database, and returns the result.
        """
        # 1. Performs the prediction
        result = self._model_pipeline(text)[0]
        label = result['label']
        confidence = result['score']

        classification = "Seguro" if label == "POSITIVE" else "Inseguro"

        # 2. Saves the response to the database
        log_entry = self.log_repository.save_log(text, classification, confidence)

        # 3. Formats the response
        return {
            "log_id": log_entry.id,
            "classification": log_entry.prediction,
            "confidence": log_entry.confidence
        }