from pydantic import BaseModel
from service.schemas.generic import TextData


class ClassificationRequest(BaseModel):
    """
    Request model for classification tasks.
    """

    text: list[TextData]
    model: str

    class Config:
        json_schema_extra = {
            "example": {
                "text": [
                    {"text": "This is an example text.", "id": "12345"},
                    {"text": "This is another example text.", "id": "67890"},
                ],
                "model": "classification_model_v1",
            }
        }
