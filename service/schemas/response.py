from pydantic import BaseModel, Field
from service.schemas.generic import TextData, ModelInfo


class ClassificationResponse(BaseModel):
    """
    Request model for classification tasks.
    """

    text: list[TextData] = Field(
        default_factory=list, description="List of text data to classify"
    )
    model: str = Field(..., description="Name of the model used for classification")


class AvailableModelsResponse(BaseModel):
    models: list[ModelInfo] = Field(
        default_factory=list, description="List of available models"
    )
