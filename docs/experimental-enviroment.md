# Experimental Environment

## Computing Platform

The machine learning experiments were conducted using Kaggle Notebooks.

GPU acceleration was enabled during model training.

## Recorded Package Versions

The following package versions were retrieved from the Kaggle
environment during the project documentation stage.

| Package | Version |
|---|---|
| PyTorch | 2.11.0+cu130 |
| Torchvision | 0.26.0+cu130 |
| NumPy | 2.1.3 |
| Pandas | 2.3.3 |
| Scikit-learn | 1.6.1 |
| Pillow | 13.0.0 |
| Matplotlib | 3.10.0 |
| Seaborn | 0.13.2 |
| tqdm | 4.67.3 |

## CUDA Configuration

The recorded PyTorch and Torchvision builds were compiled
for CUDA 13.0.

## Reproducibility Considerations

The root requirements.txt file specifies the package versions
without enforcing a hardware-specific PyTorch build.

Users should install the appropriate PyTorch distribution
for their hardware and operating system.

The package versions were retrieved during documentation.
Although the PyTorch and Torchvision versions match the
exported inference configuration, the remaining versions
may differ from those present during the original experiments.

Numerical differences may occur across hardware platforms,
CUDA configurations, and software environments.