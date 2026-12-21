# Skin Lesion Recognition Under Color and Illumination Shifts

![Python](https://img.shields.io/badge/Python-3.12-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Vite](https://img.shields.io/badge/Vite-Frontend-646CFF)
![Docker](https://img.shields.io/badge/Docker-Deployment-2496ED)
![Status](https://img.shields.io/badge/Status-Deployed-success)
![Research](https://img.shields.io/badge/Purpose-Academic%20Research-purple)
[![DOI](https://img.shields.io/static/v1?label=DOI&message=10.5281%2Fzenodo.25502755&color=blue)](https://doi.org/10.5281/zenodo.25502755)

## Table of Contents

- [Project Overview](#1-project-overview)
- [Academic Information](#2-academic-information)
- [Research Objectives](#3-research-objectives)
- [Dataset](#4-dataset)
- [Experimental Methodology](#5-experimental-methodology)
- [Experimental Results](#6-experimental-results)
- [Interactive Web Application](#7-interactive-web-application)
- [Technologies](#8-technologies)
- [Project Structure](#9-project-structure)
- [Installation and Local Development](#10-installation-and-local-development)
- [Docker Deployment](#11-docker-deployment)
- [API Endpoints](#12-api-endpoints)
- [Experiment Reproducibility](#13-experiment-reproducibility)
- [Research Limitations](#14-research-limitations)
- [References](#15-references)
- [Disclaimer](#16-disclaimer)

## 1. Project Overview

This research project investigates the effect of color augmentation on the robustness of convolutional neural networks (CNNs) for skin lesion classification under controlled color and illumination shifts.

Using the HAM10000 dataset, two ResNet-18 models are trained under equivalent experimental conditions, with color augmentation being the main independent variable.

The study focuses on class-level recall, classification performance, and model robustness when dermoscopic images are exposed to changes in brightness, contrast, saturation, and hue.

An interactive web application complements the experimental evaluation by allowing users to compare both models under controlled image transformations.

### Live Application

- **Web Application:** [Skin Lesion Recognition](https://skin-lesion-recognition.vercel.app/)

### Application Preview

![Skin Lesion Recognition Application](docs/images/application-demo.png)

*Interactive comparison of baseline and color-augmented ResNet-18 models under controlled image transformations.*

## 2. Academic Information

| Field | Information |
|---|---|
| University | University of Europe for Applied Sciences |
| Program | M.Sc. Software Engineering |
| Module | Pattern Recognition |
| Research Domain | Smart Health and Biomedical Engineering |
| Research Area | Biomedical Imaging |
| Team | The Reds — Group 7 |
| Year | 2026 |

### Team Members

- Fabio Henriquez
- Dursun Can Uzel

## 3. Research Objectives

- Preprocess and analyze the HAM10000 dermoscopic image dataset.
- Investigate the impact of color and illumination variations on skin lesion classification.
- Train and compare two ResNet-18 models with and without color augmentation.
- Evaluate classification performance and class-level recall under controlled image transformations.
- Develop an interactive web application to demonstrate and compare model predictions.

## 4. Dataset

The project uses the HAM10000 (Human Against Machine with 10,000 training images) dataset.

- **Total images:** 10,015
- **Image type:** Dermoscopic RGB images
- **Number of classes:** 7
- **Dataset split:** Approximately 70% training, 15% validation, and 15% testing
- **Input resolution:** 224 × 224 pixels

### 4.1 Skin Lesion Categories

| Code | Category |
|---|---|
| akiec | Actinic keratoses and intraepithelial carcinoma |
| bcc | Basal cell carcinoma |
| bkl | Benign keratosis-like lesions |
| df | Dermatofibroma |
| mel | Melanoma |
| nv | Melanocytic nevi |
| vasc | Vascular lesions |

### 4.2 Dataset Splitting

| Subset | Images |
|---|---:|
| Training | 6,985 |
| Validation | 1,481 |
| Testing | 1,549 |
| **Total** | **10,015** |

Lesion-based splitting is performed using the lesion identifier (`lesion_id`) to prevent images belonging to the same lesion from appearing in different subsets.

Class imbalance is addressed through class-weighted cross-entropy loss, with class weights calculated exclusively from the training subset.

#### Class Distribution Across Dataset Splits

![Dataset Split Distribution](results/figures/preprocessing/split_class_distribution.png)

*Distribution of the seven skin lesion categories across the training, validation, and test subsets.*

### 4.3 Image Preprocessing

The preprocessing pipeline includes:

- Image integrity verification.
- Duplicate image removal.
- RGB color conversion.
- Lesion-based dataset splitting.
- Image resizing to 224 × 224 pixels.
- ImageNet normalization.
- Training class weight calculation.

The normalization parameters are:

| Parameter | Red | Green | Blue |
|---|---:|---:|---:|
| Mean | 0.485 | 0.456 | 0.406 |
| Standard Deviation | 0.229 | 0.224 | 0.225 |

### 4.4 Dataset Source

HAM10000 — Harvard Dataverse

[Official Dataset Repository](https://doi.org/10.7910/DVN/DBW86T)

The original dataset is not included in this repository.
## 5. Experimental Methodology

### 5.1 Model Architecture

Both models use ResNet-18 initialized with pretrained ImageNet weights through transfer learning.

The original classification layer is replaced with a fully connected layer containing seven output units.

| Configuration | Model A — Baseline | Model B — Augmented |
|---|---|---|
| Architecture | ResNet-18 | ResNet-18 |
| Pretrained weights | ImageNet | ImageNet |
| Input size | 224 × 224 | 224 × 224 |
| Output classes | 7 | 7 |
| Color augmentation | No | Yes |
| Fine-tuning | Full network | Full network |
| Loss function | Weighted cross-entropy | Weighted cross-entropy |
| Optimizer | AdamW | AdamW |
| Learning rate | 0.0001 | 0.0001 |
| Weight decay | 0.0001 | 0.0001 |
| Batch size | 32 | 32 |
| Maximum epochs | 20 | 20 |
| Early stopping patience | 5 | 5 |
| Random seed | 42 | 42 |

Both models use the same dataset partitions, initial model parameters, and training configuration to support a controlled comparison.

Model selection is based on validation macro recall.

### 5.2 Color Augmentation

Model B applies randomized color transformations during training using Torchvision.

| Transformation | Augmentation Parameter |
|---|---:|
| Brightness | 0.15 |
| Contrast | 0.20 |
| Saturation | 0.15 |
| Hue | 0.02 |

Model A does not receive color augmentation.

Validation and original test images are not subjected to randomized color augmentation.

#### Color Augmentation Examples

![Color Augmentation Examples](results/figures/training/color_augmentation_examples.png)

*Examples of randomized color transformations applied during Model B training. Source images: HAM10000 (Tschandl et al., 2018).*

### 5.3 Robustness Evaluation

Both trained models are evaluated on the original test dataset and 24 controlled transformation conditions.

| Transformation | Evaluation Factors |
|---|---|
| Brightness | 0.60, 0.75, 0.90, 1.10, 1.25, 1.40 |
| Contrast | 0.60, 0.75, 0.90, 1.10, 1.25, 1.40 |
| Saturation | 0.60, 0.75, 0.90, 1.10, 1.25, 1.40 |
| Hue | -0.05, -0.03, -0.01, 0.01, 0.03, 0.05 |

Each transformation is applied independently to isolate its effect on model performance.

The evaluation consists of:

- 25 evaluation conditions, including the original condition.
- 50 model-condition evaluations.
- 350 class-level recall measurements.
- 77,450 individual image predictions.

### 5.4 Evaluation Metrics

The following metrics are used to evaluate classification performance and robustness:

- Accuracy
- Macro precision
- Macro recall
- Macro F1-score
- Class-level recall
- Confusion matrices
- Recall degradation
- Recall retention
- Image-level prediction stability

Class-level recall is the primary research metric because overall accuracy alone may not adequately represent performance across imbalanced skin lesion categories.

## 6. Experimental Results

### Model Training Performance

The following learning curves illustrate the training and validation performance of both models.

| Model A — Baseline | Model B — Augmented |
|---|---|
| ![Model A Training](results/figures/training/model_a_baseline_training_curves.png) | ![Model B Training](results/figures/training/model_b_augmented_training_curves.png) |

Model selection was based on validation macro recall, with early stopping used to limit overfitting.

### 6.1 Original Test Dataset

| Metric | Model A — Baseline | Model B — Augmented |
|---|---:|---:|
| Accuracy | 77.08% | **79.73%** |
| Macro Precision | 64.70% | **71.14%** |
| Macro Recall | 72.11% | **73.50%** |
| Macro F1-score | 67.80% | **72.00%** |

### 6.2 Performance Under Controlled Shifts

The following results represent the mean performance across the 24 transformed evaluation conditions.

| Metric | Model A — Baseline | Model B — Augmented |
|---|---:|---:|
| Mean Accuracy | 73.79% | **78.06%** |
| Mean Macro Recall | 66.53% | **68.76%** |
| Mean Macro F1-score | 61.78% | **68.97%** |
| Mean Macro Recall Degradation | 5.59 pp | **4.75 pp** |
| Mean Recall Retention | 92.25% | **93.54%** |
| Worst-case Macro Recall | 27.91% | **48.50%** |

> pp = percentage points.

#### Overall Robustness Comparison

![Overall Robustness Comparison](results/figures/evaluation/overall_robustness_comparison.png)

*Comparison of model robustness across the controlled color and illumination shifts.*

### 6.3 Class-Level Recall

Recall measured on the original test dataset:

| Skin Lesion Class | Model A | Model B |
|---|---:|---:|
| akiec | 71.64% | **76.12%** |
| bcc | 63.27% | 63.27% |
| bkl | 66.26% | **67.48%** |
| df | 76.92% | **84.62%** |
| mel | 55.43% | **57.07%** |
| nv | 84.32% | **87.71%** |
| vasc | **86.96%** | 78.26% |

#### Original Test Class-Level Recall

![Original Class Recall Comparison](results/figures/evaluation/original_class_recall_comparison.png)

*Comparison of recall across the seven skin lesion categories on the original test dataset.*

#### Class-Level Robustness Under Controlled Shifts

![Class-Level Robustness Heatmaps](results/figures/evaluation/class_level_robustness_heatmaps.png)

*Class-level robustness across different color and illumination transformations for both models.*

### 6.4 Key Findings

- Model B achieved higher overall classification performance on the original test dataset.
- Color augmentation reduced average macro recall degradation across the evaluated transformations.
- Model B demonstrated improved average recall robustness, measured by recall degradation, in five of the seven lesion categories.
- Model B achieved higher absolute macro recall in 16 of the 24 transformed conditions.
- Brightness transformations showed notable benefits from color augmentation.
- Improvements were not consistent across every transformation or lesion category.
- Hue transformations remained challenging for the augmented model.

These findings suggest that color augmentation can improve robustness under certain controlled image transformations, although its effectiveness depends on the transformation type and lesion category.

Detailed experimental results, classification reports, predictions, and figures are available in the [`results/`](results/) directory.

## 7. Interactive Web Application

The web application provides an interactive environment for comparing the predictions of both trained models.

### 7.1 Features

- Dermoscopic image upload.
- Controlled brightness, contrast, saturation, and hue adjustments.
- Side-by-side original and transformed image visualization.
- Inference using both ResNet-18 models within a single request.
- Predicted lesion categories and model confidence scores.
- Class probability distributions.
- Prediction change detection.
- Responsive user interface.
- Backend availability indicator.

The application supports intermediate transformation values within the experimental ranges for demonstration purposes. These intermediate values are not necessarily part of the formal robustness evaluation.

### 7.2 System Architecture

```mermaid
flowchart TD
    A[User Browser] --> B[Frontend - Vercel]
    B -->|HTTPS / REST API| C[Nginx Reverse Proxy]
    C --> D[Docker Container]
    D --> E[FastAPI Backend]
    E --> F[Image Validation]
    F --> G[Image Preprocessing and Transformation]
    G --> H[Model A - Baseline ResNet-18]
    G --> I[Model B - Augmented ResNet-18]
    H --> J[Prediction Response]
    I --> J
    J --> B
```

### 7.3 Deployment Infrastructure

| Component | Technology |
|---|---|
| Frontend hosting | Vercel |
| Backend hosting | Ubuntu Server |
| Backend framework | FastAPI |
| Inference framework | PyTorch |
| Containerization | Docker and Docker Compose |
| Reverse proxy | Nginx |
| HTTPS certificates | Let's Encrypt |
| Request protection | Rate limiting and connection limits |

The backend performs CPU-based inference using the exported model weights.

### 7.4 Application Workflow

1. The user uploads a dermoscopic image.
2. The user selects an image transformation and its intensity.
3. The frontend sends the image and transformation parameters to the REST API.
4. The backend validates and preprocesses the image.
5. The selected transformation is applied to a copy of the original model input.
6. Both models generate predictions for the original and transformed inputs.
7. The API returns predicted classes, confidence scores, class probabilities, and processed images.
8. The frontend displays the results for comparison.

## 8. Technologies

### Machine Learning and Data Analysis

- Python
- PyTorch
- Torchvision
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Pillow
- Kaggle Notebooks

### Backend Development

- FastAPI
- Uvicorn
- Pydantic
- REST API

### Frontend Development

- HTML5
- SCSS
- Vanilla JavaScript
- Vite

### Infrastructure and Version Control

- Docker
- Docker Compose
- Ubuntu
- Nginx
- Vercel
- Git
- GitHub

## 9. Project Structure

```text
skin-lesion-recognition/
│
├── data/
│   ├── splits/
│   ├── config.json
│   ├── class_weights.csv
│   └── training_config.json
│
├── docs/
│
├── models/
│   ├── model_a_baseline.pth
│   ├── model_b_augmented.pth
│   └── inference_config.json
│
├── notebooks/
│   ├── 01_data_analysis.ipynb
│   ├── 02_cnn_model_training.ipynb
│   └── 03_model_evaluation.ipynb
│
├── results/
│   ├── figures/
│   │   ├── preprocessing/
│   │   ├── training/
│   │   └── evaluation/
│   ├── tables/
│   ├── history/
│   ├── evaluation/
│   ├── predictions/
│   └── reports/
│
├── src/
│   ├── services/
│   │   ├── image_service.py
│   │   └── model_service.py
│   ├── config.py
│   ├── schemas.py
│   └── main.py
│
├── tests/
│
├── web/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── utils/
│   │   └── main.js
│   ├── index.html
│   ├── package.json
│   └── .env.example
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-api.txt
└── README.md
```

### Directory Description

| Directory | Description |
|---|---|
| `data/` | Dataset partitions and preprocessing configurations |
| `docs/` | Academic and technical documentation |
| `models/` | Exported inference weights and model configuration |
| `notebooks/` | Data analysis, model training, and experimental evaluation |
| `results/` | Experimental figures, metrics, predictions, and reports |
| `src/` | FastAPI backend and inference services |
| `web/` | Interactive frontend application |

## 10. Installation and Local Development

### 10.1 Prerequisites

- Git
- Python 3.12
- Node.js 24
- npm
- Docker and Docker Compose (optional)

### 10.2 Clone the Repository

```bash
git clone https://github.com/DDursuncanuzel/skin-lesion-recognition.git

cd skin-lesion-recognition
```

### 10.3 Backend Setup

Create a Python virtual environment:

```bash
python3.12 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the backend dependencies:

```bash
python -m pip install -r requirements-api.txt
```

Start the FastAPI server from the repository root:

```bash
python -m uvicorn src.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

> The exported inference weights must be available in the `models/` directory before starting the backend.

### 10.4 Frontend Setup

Open a separate terminal and navigate to the frontend directory:

```bash
cd web
```

Install dependencies:

```bash
npm install
```

Create a local environment configuration:

```bash
cp .env.example .env.local
```

Configure the backend URL in `.env.local`:

```env
VITE_API_BASE_URL=http://localhost:8000
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

To create a production build:

```bash
npm run build
```

To preview the production build locally:

```bash
npm run preview -- --port 5173 --strictPort
```

Stop the development server before starting the preview server on the same port.

## 11. Docker Deployment

The backend can also be executed using Docker Compose.

From the repository root, create the environment configuration:

```bash
cp .env.example .env
```

Configure the allowed frontend origins:

```env
ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Build and start the container:

```bash
docker compose up -d --build
```

Check the container status:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f skin-lesion-api
```

When using Docker Compose locally, configure the frontend API URL as:

```env
VITE_API_BASE_URL=http://localhost:8001
```

Stop the container:

```bash
docker compose down
```

### Production Deployment

The production backend is deployed on an Ubuntu server using Docker Compose.

Nginx acts as a reverse proxy, providing HTTPS termination, request rate limiting, connection limits, and request body size restrictions.

The frontend is deployed independently using Vercel.

Production frontend deployments are currently performed manually through Vercel CLI:

```bash
cd web

vercel --prod
```

Production deployment requires access to the corresponding Vercel project and its configured environment variables.

## 12. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Service and model availability |
| GET | `/api/models` | Model and class metadata |
| POST | `/api/predict` | Original and transformed image predictions |

### 12.1 Health Check

```bash
curl http://localhost:8000/api/health
```

Example response:

```json
{
  "status": "ok",
  "service": "skin-lesion-recognition-api",
  "version": "1.0.0",
  "device": "cpu",
  "models_loaded": [
    "model_a",
    "model_b"
  ]
}
```

### 12.2 Prediction Request

The prediction endpoint accepts multipart form data.

```bash
curl -X POST http://localhost:8000/api/predict \
  -F "file=@sample.jpg" \
  -F "shift_type=brightness" \
  -F "factor=0.9"
```

### 12.3 Request Parameters

| Parameter | Type | Description |
|---|---|---|
| `file` | File | Dermoscopic image |
| `shift_type` | String | Selected transformation |
| `factor` | Float | Transformation intensity |

### 12.4 Supported Transformations

| Transformation | Minimum | Maximum | Neutral Value |
|---|---:|---:|---:|
| original | 1.00 | 1.00 | 1.00 |
| brightness | 0.60 | 1.40 | 1.00 |
| contrast | 0.60 | 1.40 | 1.00 |
| saturation | 0.60 | 1.40 | 1.00 |
| hue | -0.05 | 0.05 | 0.00 |

### 12.5 Image Requirements

- Supported formats: JPEG, PNG, and WebP.
- Maximum upload size: 5 MiB.
- Maximum image size: 20 million pixels.
- Animated images are not supported.

### 12.6 Prediction Response

The prediction endpoint returns:

- Transformation metadata.
- Original image predictions for both models.
- Transformed image predictions for both models.
- Predicted lesion categories.
- Model confidence scores.
- Class probability distributions.
- Base64-encoded representations of the processed images.
- Research usage disclaimer.

## 13. Experiment Reproducibility

The machine learning experiments were conducted using Kaggle Notebooks with GPU acceleration for model training.

### 13.1 Notebook Execution Order

The experiments are organized into three sequential notebooks.
Each notebook is available as source code in this repository
and as a versioned Kaggle notebook.

| Order | Notebook | GitHub | Kaggle |
|---|---|---|---|
| 01 | Data Analysis & Preprocessing | [Source Code](notebooks/01_data_analysis.ipynb) | [Kaggle Notebook](https://www.kaggle.com/code/fabiohenriquez99/01-pr-ham10000-data-analysis?scriptVersionId=380294079) |
| 02 | CNN Model Training | [Source Code](notebooks/02_cnn_model_training.ipynb) | [Kaggle Notebook](https://www.kaggle.com/code/fabiohenriquez99/02-cnn-model-training?scriptVersionId=384793309) |
| 03 | Model Evaluation & Robustness Analysis | [Source Code](notebooks/03_model_evaluation.ipynb) | [Kaggle Notebook](https://www.kaggle.com/code/fabiohenriquez99/3-model-evaluation-and-robustness-analysis?scriptVersionId=384809831) |

The Kaggle links reference specific saved notebook versions
to support experimental reproducibility and traceability.

### 13.2 Reproduction Workflow

1. Obtain the HAM10000 dataset from its official source.
2. Attach the dataset to the first Kaggle notebook.
3. Execute Notebook 01 to generate dataset splits and preprocessing configurations.
4. Attach the dataset and Notebook 01 outputs to Notebook 02.
5. Enable GPU acceleration and internet access for pretrained weight initialization.
6. Execute Notebook 02 to train both models and export their inference weights.
7. Attach the dataset, preprocessing outputs, and trained model exports to Notebook 03.
8. Execute Notebook 03 to reproduce the experimental evaluation.

### 13.3 Reproducibility Considerations

The notebooks use Kaggle-specific input and output paths. These paths must be adapted if the experiments are executed in a different environment.

Random seeds, dataset partitions, training configurations, and inference configurations are retained to support reproducibility.

Minor numerical differences may occur across hardware platforms and software environments.

For additional information about the recorded Kaggle environment
and package versions, see the
[Experimental Environment](docs/experimental-environment.md).

### 13.4 Inference Validation

The exported model weights were validated against predictions generated during the Kaggle experiments using a selected test image.

The local and deployed backend reproduced the expected predicted classes and closely matched the corresponding confidence scores.

This validation supports consistency between the experimental preprocessing pipeline and the deployed inference pipeline for the tested example. It does not constitute exhaustive validation across the complete test dataset.

## 14. Research Limitations

- The experiments are based on a single dermoscopic image dataset.
- Both models use the same ResNet-18 architecture.
- The dataset contains substantial class imbalance.
- Minority classes have relatively small test sample sizes.
- Color and illumination shifts are simulated rather than collected from different real-world imaging devices.
- The reported results are based on a single training run per model.
- Statistical significance and clinical validity have not been established.
- The deployed application is intended for experimental demonstration rather than clinical use.
- The production infrastructure has not undergone exhaustive concurrent load testing.

## 15. References

### HAM10000 Dataset

Tschandl, P., Rosendahl, C., & Kittler, H. (2018). The HAM10000 dataset, a large collection of multi-source dermatoscopic images of common pigmented skin lesions. *Scientific Data, 5*, 180161.

- [Research Paper](https://doi.org/10.1038/sdata.2018.161)
- [Dataset Repository](https://doi.org/10.7910/DVN/DBW86T)

### ResNet Architecture

He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep Residual Learning for Image Recognition. *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*.

- [Research Paper](https://doi.org/10.1109/CVPR.2016.90)

### Technical Documentation

- [PyTorch](https://pytorch.org/)
- [Torchvision](https://docs.pytorch.org/vision/stable/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Vite](https://vite.dev/)
- [Docker](https://docs.docker.com/)

## Licensing

The original project source code and documentation
are licensed under the [MIT License](LICENSE).

The HAM10000 dataset, third-party resources, and trained
model weights are subject to separate usage conditions.

See [Third-Party Notices](THIRD_PARTY_NOTICES.md)
for additional licensing and attribution information.

## 16. Disclaimer

> **For academic research and educational purposes only.**

This project is developed exclusively for academic research and educational purposes.

The trained models and web application are not medical devices and must not be used for clinical diagnosis, medical decision-making, or as a substitute for professional medical advice.

Model confidence scores represent computational prediction scores and should not be interpreted as clinically validated probabilities.

Users should only upload appropriately authorized and anonymized research images.

---

<div align="center">

### Developed by The Reds — Group 7

**Fabio Henriquez & Dursun Can Uzel**

M.Sc. Software Engineering

University of Europe for Applied Sciences

Pattern Recognition · 2026

</div>
