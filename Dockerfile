FROM python:3.12-slim

# Python runtime configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1

# Limit CPU thread usage
ENV OMP_NUM_THREADS=1
ENV MKL_NUM_THREADS=1

WORKDIR /app

# Copy dependencies
COPY requirements-api.txt .

# Install CPU-only PyTorch and Torchvision
RUN pip install \
    torch==2.11.0 \
    torchvision==0.26.0 \
    --index-url https://download.pytorch.org/whl/cpu

# Install remaining API dependencies
RUN pip install -r requirements-api.txt

# Copy backend and trained models
COPY src/ ./src/
COPY models/ ./models/

# Create a non-root application user
RUN useradd --create-home appuser

USER appuser

EXPOSE 8000

# Start FastAPI
CMD ["python", "-m", "uvicorn", "src.main:app", \
     "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]