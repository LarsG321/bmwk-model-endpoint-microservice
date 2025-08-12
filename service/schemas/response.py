from pydantic import BaseModel
from service.schemas.generic import TextData


class ClassificationResponse(BaseModel):
    """
    Request model for classification tasks.
    """

    text: list[TextData]
    model: str
