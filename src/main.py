from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from src.config import MODEL_CONFIG, CLASS_NAMES
from src.services.model_service import ModelService
from fastapi import File, Form, HTTPException, UploadFile
from PIL import UnidentifiedImageError, Image

from src.schemas import PredictionResponse, ShiftType
from src.services.image_service import ImageService


from fastapi.middleware.cors import CORSMiddleware

from src.config import ALLOWED_ORIGINS, MAX_UPLOAD_SIZE

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application startup and shutdown."""

    # Load trained models during application startup
    model_service = ModelService()
    model_service.load_models()

    app.state.model_service = model_service
    app.state.image_service = ImageService()

    yield

    # Release models during application shutdown
    model_service.models.clear()


app = FastAPI(
    title="Skin Lesion Recognition API",
    description=(
        "Comparative analysis of skin lesion classification "
        "under controlled color and illumination shifts. "
        "For research purposes only, not for clinical diagnosis."
    ),
    version="1.0.0",
    lifespan=lifespan
)

# Configure Cross-Origin Resource Sharing
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


@app.get("/api/health", tags=["Health"])
def health_check(request: Request):
    """Check API status and model availability."""

    model_service = request.app.state.model_service

    return {
        "status": "ok",
        "service": "skin-lesion-recognition-api",
        "version": "1.0.0",
        "device": str(model_service.device),
        "models_loaded": list(model_service.models.keys())
    }


@app.get("/api/models", tags=["Models"])
def get_models():
    """Return model metadata and classification categories."""

    return {
        "architecture": "ResNet-18",
        "models": MODEL_CONFIG,
        "classes": CLASS_NAMES
    }


    #method

@app.post(
    "/api/predict",
    response_model=PredictionResponse,
    tags=["Predictions"]
)
def predict(
    request: Request,
    file: UploadFile = File(...),
    shift_type: ShiftType = Form("original"),
    factor: float = Form(1.0)
):
    """Compare model predictions under controlled image shifts."""

    model_service = request.app.state.model_service
    image_service = request.app.state.image_service
    """Compare model predictions under controlled image shifts."""

    model_service = request.app.state.model_service
    image_service = request.app.state.image_service


    #max_file_size = 5 * 1024 * 1024

    image_bytes = file.file.read(MAX_UPLOAD_SIZE + 1)

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    if len(image_bytes) > MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image size must not exceed 5 MB."
        )

    try:
        # Load and resize the original image
        image = image_service.load_image(image_bytes)

        original_image = image_service.resize_image(image)

        # Apply the selected transformation
        transformed_image = image_service.apply_shift(
            original_image,
            shift_type,
            factor
        )

    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise HTTPException(
            status_code=400,
            detail="Invalid or unsupported image file."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    # Prepare input tensors
    original_tensor = image_service.prepare_tensor(
        original_image
    )

    transformed_tensor = image_service.prepare_tensor(
        transformed_image
    )

    # Generate predictions using both models
    original_predictions = model_service.predict_all(
        original_tensor
    )

    if shift_type == "original":
        transformed_predictions = original_predictions
        factor = 1.0
    else:
        transformed_predictions = model_service.predict_all(
            transformed_tensor
        )

    # Return the complete comparison
    return {
        "transformation": {
            "type": shift_type,
            "factor": factor
        },
        "original": original_predictions,
        "transformed": transformed_predictions,
        "original_image": image_service.encode_image(
            original_image
        ),
        "transformed_image": image_service.encode_image(
            transformed_image
        ),
        "disclaimer": (
            "For research and educational purposes only. "
            "Not intended for clinical diagnosis."
        )
    }