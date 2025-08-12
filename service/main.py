from fastapi import FastAPI
import pickle
from pathlib import Path
from service.routers import models


APP = FastAPI(
    title="Model Endpoint Microservice",
    description="this microservice provides an endpoint for model inference for the project 'Soziale Ungerechtigkeit in der Energiewende'",
    version="1.0.0",
)

APP.include_router(models.router)


LATEST_MODEL_FILENAME = "model.pkl"


@APP.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}


if __name__ == "__main__":
    # define what should happen when the script is run directly^

    # print("Loading the latest model...")
    # MODEL = load_classification_model()

    print("Starting the FastAPI application...")

    print("Hello World! This is the main script of the FastAPI application.")
