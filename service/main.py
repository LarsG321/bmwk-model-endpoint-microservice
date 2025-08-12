from fastapi import FastAPI
import pickle
from pathlib import Path

APP = FastAPI(
    title="Model Endpoint Microservice",
    description="this microservice provides an endpoint for model inference for the project 'Soziale Ungerechtigkeit in der Energiewende'",
    version="1.0.0",
)

LATEST_MODEL_FILENAME = "model.pkl"


def load_classification_model():
    """Load the classification model which is used for classifiying texts into relevant and not relevant texts.

    Returns:
        pytorch model: The loaded classification model for text classification.
    """
    model_path = Path(__file__).parent / "saved-models" / LATEST_MODEL_FILENAME
    classification_model = pickle.load(open(str(model_path.absolute()), "rb"))

    return classification_model


if __name__ == "__main__":
    # define what should happen when the script is run directly^

    print("Loading the latest model...")
    MODEL = load_classification_model()

    print("Starting the FastAPI application...")

    print("Hello World! This is the main script of the FastAPI application.")
