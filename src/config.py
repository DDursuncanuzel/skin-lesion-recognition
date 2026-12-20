import json
from pathlib import Path
import os

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

MODELS_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

# Inference configuration
INFERENCE_CONFIG_PATH = MODELS_DIR / "inference_config.json"

with INFERENCE_CONFIG_PATH.open("r", encoding="utf-8") as file:
    INFERENCE_CONFIG = json.load(file)

# Model configuration
NUM_CLASSES = INFERENCE_CONFIG["num_classes"]

INPUT_CONFIG = INFERENCE_CONFIG["input"]
NORMALIZATION_CONFIG = INFERENCE_CONFIG["normalization"]

CLASS_TO_INDEX = INFERENCE_CONFIG["class_to_index"]
INDEX_TO_CLASS = INFERENCE_CONFIG["index_to_class"]
CLASS_NAMES = INFERENCE_CONFIG["class_names"]

MODEL_CONFIG = INFERENCE_CONFIG["models"]

# Controlled experimental shifts
SHIFT_FACTORS = {
    "brightness": [0.6, 0.75, 0.9, 1.1, 1.25, 1.4],
    "contrast": [0.6, 0.75, 0.9, 1.1, 1.25, 1.4],
    "saturation": [0.6, 0.75, 0.9, 1.1, 1.25, 1.4],
    "hue": [-0.05, -0.03, -0.01, 0.01, 0.03, 0.05]
}


# Allowed frontend origins
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]

# Image upload restrictions
MAX_UPLOAD_SIZE = 5 * 1024 * 1024

MAX_IMAGE_PIXELS = 20_000_000

ALLOWED_IMAGE_FORMATS = {
    "JPEG",
    "PNG",
    "WEBP"
}