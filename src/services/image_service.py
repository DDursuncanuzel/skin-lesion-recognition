from io import BytesIO

from PIL import Image
from torchvision import transforms
from torchvision.transforms import InterpolationMode

from src.config import (
    INPUT_CONFIG,
    NORMALIZATION_CONFIG,
)


from torchvision.transforms import functional as TF
from src.config import SHIFT_FACTORS
import base64

from src.config import MAX_IMAGE_PIXELS, ALLOWED_IMAGE_FORMATS

class ImageService:
    """Manage image preprocessing for model inference."""

    def __init__(self):

        self.resize = transforms.Resize(
            size=(
                INPUT_CONFIG["height"],
                INPUT_CONFIG["width"]
            ),
            interpolation=InterpolationMode.BILINEAR,
            antialias=INPUT_CONFIG["antialias"]
        )

        self.tensor_transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize(
                mean=NORMALIZATION_CONFIG["mean"],
                std=NORMALIZATION_CONFIG["std"]
            )
        ])

    def load_image(self, image_bytes: bytes) -> Image.Image:
        """Load and validate an uploaded image."""

        with Image.open(BytesIO(image_bytes)) as image:

            # Validate image format
            if image.format not in ALLOWED_IMAGE_FORMATS:
                raise ValueError(
                    "Unsupported image format. "
                    "Only JPEG, PNG and WEBP are allowed."
                )

            # Validate image dimensions
            width, height = image.size

            if width * height > MAX_IMAGE_PIXELS:
                raise ValueError(
                    "Image exceeds the maximum allowed "
                    "resolution of 20 megapixels."
                )

            # Reject animated images
            if getattr(image, "is_animated", False):
                raise ValueError(
                    "Animated images are not supported."
                )

         
            image.load()

           
            return image.convert("RGB")

    def resize_image(self, image: Image.Image) -> Image.Image:
        """Resize the image to the expected model input size."""

        return self.resize(image)

    def prepare_tensor(self, image: Image.Image):
        """Convert a resized image into a normalized batch tensor."""

        tensor = self.tensor_transform(image)

        return tensor.unsqueeze(0)

    def preprocess(self, image: Image.Image):
        """Apply the complete inference preprocessing pipeline."""

        resized_image = self.resize_image(image)

        return self.prepare_tensor(resized_image)

    def apply_shift(
        self,
        image: Image.Image,
        shift_type: str,
        factor: float
    ) -> Image.Image:
        """Apply a controlled color or illumination shift."""

        if shift_type == "original":
            return image.copy()

        # Validate transformation type
        if shift_type not in SHIFT_FACTORS:
            raise ValueError(f"Unsupported shift: {shift_type}")

        # Validate factor within the experimental range
        min_factor = min(SHIFT_FACTORS[shift_type])
        max_factor = max(SHIFT_FACTORS[shift_type])

        if not min_factor <= factor <= max_factor:
            raise ValueError(
                f"Factor must be between {min_factor} "
                f"and {max_factor} for {shift_type}"
            )

        # Available image transformations
        transformations = {
            "brightness": TF.adjust_brightness,
            "contrast": TF.adjust_contrast,
            "saturation": TF.adjust_saturation,
            "hue": TF.adjust_hue
        }

        return transformations[shift_type](image, factor)

    # def apply_shift(
    #     self,
    #     image: Image.Image,
    #     shift_type: str,
    #     factor: float
    # ) -> Image.Image:
    #     """Apply a controlled color or illumination shift."""

    #     if shift_type == "original":
    #         return image.copy()

    #     if shift_type not in SHIFT_FACTORS:
    #         raise ValueError(f"Unsupported shift: {shift_type}")

    #     if factor not in SHIFT_FACTORS[shift_type]:
    #         raise ValueError(
    #             f"Invalid factor {factor} for {shift_type}"
    #         )

    #     transformations = {
    #         "brightness": TF.adjust_brightness,
    #         "contrast": TF.adjust_contrast,
    #         "saturation": TF.adjust_saturation,
    #         "hue": TF.adjust_hue
    #     }

    #     return transformations[shift_type](image, factor)


    def encode_image(self, image: Image.Image) -> str:
        """Encode an image as a Base64 data URL."""

        buffer = BytesIO()

        image.save(buffer, format="PNG")

        encoded_image = base64.b64encode(
            buffer.getvalue()
        ).decode("utf-8")

        return f"data:image/png;base64,{encoded_image}"