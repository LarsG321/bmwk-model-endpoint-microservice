from pathlib import Path
import torch
import pickle


def retrieve_available_model_names() -> list[str]:
    """Retrieve the list of available models from the saved-models directory.

    Returns:
        list: A list of model names available in the saved-models directory.
    """
    models_dir = Path("saved-models/")
    print(models_dir.absolute())
    model_files = [f.stem for f in models_dir.glob("*.pkl") if f.is_file()]

    return model_files


def load_classification_model(
    model_name: str,
) -> torch.nn.Module:
    """Load the classification model which is used for classifiying texts into relevant and not relevant texts.

    Returns:
        pytorch model: The loaded classification model for text classification.
    """
    model_path = Path("saved-models") / f"{model_name}.pkl"
    classification_model = pickle.load(open(str(model_path.absolute()), "rb"))

    return classification_model
