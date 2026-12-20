import csv
import sys
from pathlib import Path

import requests


BASE_DIR = Path(__file__).resolve().parent.parent

API_URL = "http://127.0.0.1:8000/api/predict"

PREDICTIONS_PATH = (
    BASE_DIR
    / "results"
    / "predictions"
    / "robustness_predictions.csv"
)

IMAGE_ID = "ISIC_0031401"

SHIFT_TYPE = "brightness"
SHIFT_FACTOR = 0.9

TOLERANCE = 1e-4

MODEL_MAPPING = {
    "model_a": "Model A - Baseline",
    "model_b": "Model B - Augmented"
}

CONDITION_MAPPING = {
    "original": "original",
    "transformed": "brightness_decrease_mild"
}


def load_expected_predictions():
    """Load reference predictions generated in Kaggle."""

    expected = {}

    with PREDICTIONS_PATH.open(
        "r", encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            if row["image_id"] != IMAGE_ID:
                continue

            key = (row["model"], row["condition"])
            expected[key] = row

    return expected


def request_predictions(image_path):
    """Send an image to the FastAPI prediction endpoint."""

    with image_path.open("rb") as image_file:

        response = requests.post(
            API_URL,
            files={
                "file": (
                    image_path.name,
                    image_file,
                    "image/jpeg"
                )
            },
            data={
                "shift_type": SHIFT_TYPE,
                "factor": SHIFT_FACTOR
            },
            timeout=60
        )

    response.raise_for_status()

    return response.json()


def validate_predictions(actual, expected):
    """Compare API predictions against Kaggle results."""

    all_passed = True

    for image_type, condition in CONDITION_MAPPING.items():

        for model_id, model_name in MODEL_MAPPING.items():

            prediction = actual[image_type][model_id]

            reference = expected[(model_name, condition)]

            expected_class = reference["predicted_class"]
            actual_class = prediction["prediction"]

            expected_confidence = float(
                reference["confidence"]
            )

            actual_confidence = prediction["confidence"]

            confidence_difference = abs(
                expected_confidence - actual_confidence
            )

            probability_difference = max(
                abs(
                    probability
                    - float(reference[f"prob_{class_code}"])
                )
                for class_code, probability
                in prediction["probabilities"].items()
            )

            passed = (
                actual_class == expected_class
                and confidence_difference <= TOLERANCE
                and probability_difference <= TOLERANCE
            )

            all_passed = all_passed and passed

            print(f"\n{model_name} | {image_type}")
            print("-" * 50)

            print(f"Expected class: {expected_class}")
            print(f"Actual class:   {actual_class}")

            print(
                f"Expected confidence: "
                f"{expected_confidence:.8f}"
            )

            print(
                f"Actual confidence:   "
                f"{actual_confidence:.8f}"
            )

            print(
                f"Confidence difference: "
                f"{confidence_difference:.8f}"
            )

            print(
                f"Max probability difference: "
                f"{probability_difference:.8f}"
            )

            print(f"Result: {'PASS' if passed else 'FAIL'}")

    return all_passed


def main():

    if len(sys.argv) != 2:
        print(
            "Usage: python tests/validate_kaggle_parity.py "
            "<image_path>"
        )
        sys.exit(1)

    image_path = Path(sys.argv[1])

    if not image_path.is_file():
        print(f"Image not found: {image_path}")
        sys.exit(1)

    if image_path.stem != IMAGE_ID:
        print(f"Expected image: {IMAGE_ID}")
        sys.exit(1)

    expected = load_expected_predictions()

    actual = request_predictions(image_path)

    passed = validate_predictions(actual, expected)

    print("\n" + "=" * 50)

    if passed:
        print("KAGGLE PARITY VALIDATION: PASSED")
    else:
        print("KAGGLE PARITY VALIDATION: FAILED")

    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()