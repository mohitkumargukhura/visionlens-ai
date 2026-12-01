# VisionLens AI

**Learn computer vision. Train a model. Build your own AI application.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.12-FF6F00)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![License](https://img.shields.io/badge/License-MIT-blue)
![Project](https://img.shields.io/badge/Project-Educational-purple)

[Live demo](https://visionlens-ai.vercel.app) · [API documentation](https://visionlens-ai.onrender.com/docs) · [Build your own](docs/BUILD_YOUR_OWN.md)

## About

VisionLens AI is a personal learning project developed during an AI internship to explore image classification, machine learning and AI-assisted software development. The original model was trained using images downloaded from Kaggle and Google Teachable Machine, then integrated into a browser-based application.

This repository preserves that experiment and provides a general learning guide for anyone interested in creating their own image classifier. No original training dataset is required to follow the tutorial.

## Features

- Webcam-based image classification with periodic predictions
- Prediction labels, confidence scores and per-class scores
- Python inference API and browser-based dashboard
- Exported Keras model and deployment configuration

## Architecture

```mermaid
flowchart LR
    A[Training images] --> B[Teachable Machine]
    B --> C[Keras model]
    D[Browser camera] --> E[FastAPI backend]
    C --> E
    E --> F[Prediction and scores]
    F --> G[Web dashboard]
```

The browser captures an image and sends it to the backend. The backend preprocesses the image, runs the trained model and returns prediction scores. The dashboard displays the result.

## Learning guide

| Guide | What you will learn |
| --- | --- |
| [Build your own classifier](docs/BUILD_YOUR_OWN.md) | Choose a task, prepare data, train and export a model, build and test an application |
| [AI prompts](docs/AI_PROMPTS.md) | Use AI assistants to generate and understand code |
| [Deployment](docs/DEPLOYMENT.md) | Run locally and deploy a frontend and backend |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Diagnose common problems and understand limitations |

Try classifying fruits, plants, recyclable materials or everyday objects.

## Technology stack

| Layer | Technology |
| --- | --- |
| Dataset source | Kaggle |
| Model training | Google Teachable Machine |
| Inference | TensorFlow / Keras |
| Backend | Python, FastAPI, Pillow, NumPy |
| Frontend | HTML, CSS, JavaScript |
| Hosting configuration | Render and Vercel |

## Quick start

Install Git and Python 3.11, then follow the [local setup instructions](docs/DEPLOYMENT.md) for environment activation and frontend configuration.

```bash
git clone https://github.com/mohitkumargukhura/visionlens-ai.git
cd visionlens-ai
python -m venv .venv
```

After activating the virtual environment:
```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Visit http://127.0.0.1:8000/docs to explore the API. Configure the frontend to use the local backend before running it.

## API overview

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | / | API root |
| GET | /health | Service and model status |
| GET | /labels | Available labels |
| POST | /predict | Classify a base64-encoded image in a JSON image field |

## Project structure

```text
visionlens-ai/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── models/
│       ├── keras_model.h5
│       └── labels.txt
├── frontend/
│   └── index.html
├── docs/
│   ├── BUILD_YOUR_OWN.md
│   ├── AI_PROMPTS.md
│   ├── DEPLOYMENT.md
│   └── TROUBLESHOOTING.md
├── render.yaml
├── LICENSE
└── README.md
```

## Limitations and privacy

This is an educational prototype, not a production or validated AI system. No verified accuracy benchmark is available. The original model uses a small set of labels including gender-related categories; appearance cannot reliably establish a person's gender. The tutorial instead recommends object classification. Model scores are not guarantees of correctness. Camera frames are transmitted to the configured backend; avoid sensitive images. The original API lacks production-grade safeguards. Hosted demo availability may vary.

## License and acknowledgments

The repository contains an [MIT license](LICENSE). Third-party datasets and model assets may have separate terms; the exact original Kaggle dataset and its license have not been documented here. Check applicable terms before redistributing data or model assets.

Built as an internship learning experiment using Kaggle, Google Teachable Machine and AI-assisted development.
