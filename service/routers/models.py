from fastapi import APIRouter, HTTPException, Depends
import os
from typing import List, Dict, Any
import glob

from service.schemas.response import AvailableModelsResponse, ModelInfo
from service.src.models import retrieve_available_model_names

router = APIRouter(
    prefix="/classify",
    tags=["text-classification"],
    responses={404: {"description": "Not found"}},
)


@router.get("/", response_model=AvailableModelsResponse)
async def get_available_models():
    """
    Get a list of all available models for text classification.
    """

    models = retrieve_available_model_names()

    result = [
        ModelInfo(
            name=model_name,
            description=f"Text classification model: {model_name}",
            type="text-classification",
        )
        for model_name in models
    ]

    return AvailableModelsResponse(models=result)
