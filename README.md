# Pneumonia Classification System

This project uses a customized CNN to classify chest X-ray images as Normal or Pneumonia.

## Dataset and Model

- Dataset: 400 chest X-ray images
- Image size: 128 × 128 grayscale
- Training: 70%
- Validation: 15%
- Testing: 15%
- Training epochs: 10
- Framework: TensorFlow and Keras
- Web interface: Gradio

## Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 83.33% |
| Precision | 85.71% |
| Recall | 80.00% |
| Specificity | 86.67% |
| F1-score | 82.76% |

## Trained Model

The trained `pneumonia_model.keras` file is available in the Releases section (v1.0). Download it and place it in the same folder as `app.py` to run the application.

## Disclaimer

This project is for academic and research purposes only. It is not a medical diagnostic tool.
