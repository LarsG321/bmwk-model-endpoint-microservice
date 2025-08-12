from pydantic import BaseModel, Field


class ModelInfo(BaseModel):
    """Defines the structure for model information."""

    name: str = Field(..., description="Name of the model")
    description: str = Field(..., description="Description of the model")
    type: str = Field(..., description="Type of the model (e.g., text-classification)")


class TextData(BaseModel):
    """
    Base model for text data. This model is used to encapsulate text and its associated metadata such as ID.
    """

    text: str
    id: str

    class Config:
        json_schema_extra = {
            "example": [
                {"text": "This is an example text.", id: "12345"},
                {"text": "This is another example text.", id: "67890"},
            ]
        }
