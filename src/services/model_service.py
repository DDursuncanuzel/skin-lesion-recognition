import torch
from torch import nn
from torchvision.models import resnet18

from src.config import (
    MODELS_DIR,
    NUM_CLASSES,
    MODEL_CONFIG,
)
from src.config import INDEX_TO_CLASS, CLASS_NAMES


class ModelService:
    """Manage trained models and inference operations."""

    def __init__(self):
        self.device = torch.device("cpu")
        self.models = {}

    def _load_model(self, filename: str) -> nn.Module:
        """Reconstruct ResNet-18 and load trained weights."""

        model_path = MODELS_DIR / filename

        if not model_path.is_file():
            raise FileNotFoundError(
                f"Model file not found: {model_path}"
            )

        # original model architecture
        model = resnet18(weights=None)

        # Replace the classification layer
        model.fc = nn.Linear(
            model.fc.in_features,
            NUM_CLASSES
        )

        # Load trained weights
        state_dict = torch.load(
            model_path,
            map_location=self.device,
            weights_only=True
        )

        model.load_state_dict(state_dict)

        # Prepare the model for inference
        model.to(self.device)
        model.eval()

        return model

    def load_models(self):
        """Load all configured models into memory."""

        for model_id, config in MODEL_CONFIG.items():

            print(f"Loading {model_id}: {config['name']}")

            self.models[model_id] = self._load_model(
                config["filename"]
            )

        print("All models loaded successfully.")

    def get_model(self, model_id: str) -> nn.Module:
        """Return a previously loaded model."""

        if model_id not in self.models:
            raise ValueError(f"Unknown model: {model_id}")

        return self.models[model_id]

    def predict(
        self,
        model_id: str,
        tensor: torch.Tensor
    ) -> dict:
        """Generate a prediction using a trained model."""

        model = self.get_model(model_id)

        tensor = tensor.to(self.device)

        with torch.inference_mode():

            logits = model(tensor)

            probabilities = torch.softmax(
                logits,
                dim=1
            )[0]

        predicted_index = int(
            torch.argmax(probabilities).item()
        )

        predicted_class = INDEX_TO_CLASS[
            str(predicted_index)
        ]

        class_probabilities = {
            INDEX_TO_CLASS[str(index)]: float(probability)
            for index, probability in enumerate(
                probabilities.tolist()
            )
        }

        return {
            "model_id": model_id,
            "prediction": predicted_class,
            "class_name": CLASS_NAMES[predicted_class],
            "confidence": float(
                probabilities[predicted_index].item()
            ),
            "probabilities": class_probabilities
        }

    def predict_all(
        self,
        tensor: torch.Tensor
    ) -> dict:
        """Generate predictions using all loaded models."""

        return {
            model_id: self.predict(model_id, tensor)
            for model_id in self.models
        }