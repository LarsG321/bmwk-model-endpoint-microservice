from pydantic import BaseModel


class TextData(BaseModel):
    """
    Base model for text data. This model is used to encapsulate text and its associated metadata such as ID.
    """

    text: str
    id: str

    class Config:
        schema_extra = {
            "example": [
                {"text": "This is an example text.", id: "12345"},
                {"text": "This is another example text.", id: "67890"},
            ]
        }
