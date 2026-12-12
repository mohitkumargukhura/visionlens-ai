from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from tensorflow.keras.models import load_model
from PIL import Image, UnidentifiedImageError
import numpy as np
import base64
import io
import binascii
import logging
from pathlib import Path

logger = logging.getLogger(__name__)
MAX_IMAGE_BYTES = 2 * 1024 * 1024
MAX_IMAGE_PIXELS = 12_000_000
MAX_BASE64_CHARS = 4 * ((MAX_IMAGE_BYTES + 2) // 3)

# --------------------------------------------------
# App
# --------------------------------------------------

app = FastAPI(
    title="VisionLens AI",
    description="Real-Time Image Classification API",
    version="1.0.0"
)

# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Load Model Once
# --------------------------------------------------

MODEL_DIR = Path(__file__).resolve().parent / "models"
MODEL_PATH = MODEL_DIR / "keras_model.h5"
LABELS_PATH = MODEL_DIR / "labels.txt"

model = load_model(MODEL_PATH, compile=False)

with open(LABELS_PATH, "r", encoding="utf-8") as f:
    raw_labels = f.readlines()

labels = [line.strip().split(maxsplit=1)[1] for line in raw_labels if line.strip()]

# --------------------------------------------------
# Request Model
# --------------------------------------------------

class PredictionRequest(BaseModel):
    image: str

# --------------------------------------------------
# Helpers
# --------------------------------------------------

def decode_image(image_data):
    if image_data.startswith("data:"):
        header, sep, image_data = image_data.partition(",")
        if not sep or not header.startswith("data:image/") or not header.endswith(";base64"):
            raise HTTPException(status_code=400, detail="Invalid image data URL")

    if len(image_data) > MAX_BASE64_CHARS:
        raise HTTPException(status_code=413, detail="Image exceeds 2 MiB limit")

    try:
        image_bytes = base64.b64decode(image_data, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise HTTPException(status_code=400, detail="Invalid base64 image") from exc

    if not image_bytes:
        raise HTTPException(status_code=400, detail="Image is empty")
    if len(image_bytes) > MAX_IMAGE_BYTES:
        raise HTTPException(status_code=413, detail="Image exceeds 2 MiB limit")
    return image_bytes


def preprocess_image(image_bytes):
    try:
        with Image.open(io.BytesIO(image_bytes)) as source:
            if source.width * source.height > MAX_IMAGE_PIXELS:
                raise HTTPException(status_code=413, detail="Image exceeds pixel limit")
            image = source.convert("RGB").resize((224, 224))
    except Image.DecompressionBombError as exc:
        raise HTTPException(status_code=413, detail="Image exceeds pixel limit") from exc
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise HTTPException(status_code=400, detail="Invalid or unsupported image") from exc

    image_array = np.asarray(image)

    normalized_image_array = (
        image_array.astype(np.float32) / 127.5
    ) - 1

    data = np.expand_dims(
        normalized_image_array,
        axis=0
    )

    return data

# --------------------------------------------------
# Routes
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "name": "VisionLens AI",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "online",
        "model": "loaded",
        "classes": len(labels)
    }

@app.get("/labels")
def get_labels():
    return {
        "classes": labels
    }

@app.post("/predict")
def predict(request: PredictionRequest):

    try:
        data = preprocess_image(decode_image(request.image))

        predictions = model.predict(
            data,
            verbose=0
        )[0]

        if len(predictions) != len(labels) or not np.all(np.isfinite(predictions)):
            raise RuntimeError("Model output does not match configured labels")

        best_index = int(np.argmax(predictions))

        result_scores = []

        for i, score in enumerate(predictions):
            result_scores.append({
                "label": labels[i],
                "score": round(float(score * 100), 2)
            })

        result_scores.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return {
            "prediction": labels[best_index],
            "confidence": round(
                float(predictions[best_index] * 100),
                2
            ),
            "scores": result_scores
        }

    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        ) from exc
