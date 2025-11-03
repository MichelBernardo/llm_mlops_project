from sqlalchemy.orm import Session
from app.db import models
from app.models import schemas


class LogRepository:
    def __init__(self, db: Session):
        self.db = db

    def save_log(self, text: str, prediction: str, confidence: float) -> models.PredictionLog:
        """
        Creates and saves a new prediction log in the database.
        """
        db_log = models.PredictionLog(
            input_text=text,
            prediction=prediction,
            confidence=confidence
        )

        self.db.add(db_log)
        self.db.commit()
        self.db.refresh(db_log)

        return db_log