# Skin Lesion Recognition

## Project Overview

This project investigates the effect of color augmentation
on CNN performance under different color and illumination
conditions using the HAM10000 dataset.

## Team - The Reds (Group 7)

- Fabio Henriquez
- Dursun Can Uzel

## Dataset

- HAM10000
- 10,015 dermoscopic images
- 7 skin lesion categories
- Lesion-based data splitting (70/15/15)

## Models

- Model A: ResNet-18 without color augmentation.
- Model B: ResNet-18 with color augmentation.

## Technologies

- Python
- PyTorch and Torchvision
- Pandas and NumPy
- Pillow
- Scikit-learn
- Matplotlib

## Project Structure

- data/ - Dataset
- docs/ - Project documentation
- models/ - Trained models
- notebooks/ - Data analysis and experiments
- results/ - Experimental results
- src/ - Source code
- web/ - Web interface

## Installation

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment (macOS/Linux):

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Disclaimer

This project is intended for academic research
purposes only, not for clinical diagnosis.