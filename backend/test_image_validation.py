"""Regression tests for upload validation; no TensorFlow model is needed."""
import base64
import importlib.util
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

from fastapi import HTTPException
import numpy as np
from PIL import Image

# Replace the model loader only while importing the app. These tests never
# perform real inference or require a TensorFlow installation.
model = Mock()
models = Mock(load_model=Mock(return_value=model))
with patch.dict(sys.modules, {
    "tensorflow": Mock(),
    "tensorflow.keras": Mock(),
    "tensorflow.keras.models": models,
}):
    spec = importlib.util.spec_from_file_location(
        "visionlens_test_app", Path(__file__).with_name("app.py")
    )
    api = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(api)


def sample_image():
    buffer = io.BytesIO()
    Image.new("RGB", (16, 12), (255, 0, 0)).save(buffer, format="PNG")
    return buffer.getvalue()


class ImageValidationTests(unittest.TestCase):
    def assert_http_error(self, status, function, *args):
        with self.assertRaises(HTTPException) as caught:
            function(*args)
        self.assertEqual(caught.exception.status_code, status)

    def test_plain_and_data_url_base64(self):
        raw = sample_image()
        encoded = base64.b64encode(raw).decode("ascii")
        self.assertEqual(api.decode_image(encoded), raw)
        self.assertEqual(api.decode_image("data:image/png;base64," + encoded), raw)

    def test_invalid_or_empty_base64(self):
        for value in ("", "not base64!", "data:text/plain;base64,YQ==",
                      "data:image/png;base64"):
            with self.subTest(value=value):
                self.assert_http_error(400, api.decode_image, value)

    def test_encoded_and_decoded_size_limits(self):
        self.assert_http_error(413, api.decode_image, "A" * (api.MAX_BASE64_CHARS + 4))
        value = base64.b64encode(b"x" * (api.MAX_IMAGE_BYTES + 1)).decode("ascii")
        self.assert_http_error(413, api.decode_image, value)

    def test_invalid_image_and_pixel_limit(self):
        self.assert_http_error(400, api.preprocess_image, b"not an image")
        with patch.object(api, "MAX_IMAGE_PIXELS", 100):
            self.assert_http_error(413, api.preprocess_image, sample_image())

    def test_preprocessing_shape_and_range(self):
        data = api.preprocess_image(sample_image())
        self.assertEqual(data.shape, (1, 224, 224, 3))
        self.assertEqual(data.dtype, np.float32)
        self.assertTrue(np.all(data >= -1) and np.all(data <= 1))

    def test_prediction_preserves_client_error(self):
        self.assert_http_error(400, api.predict, api.PredictionRequest(image="!"))

    def test_inference_errors_are_sanitized(self):
        encoded = base64.b64encode(sample_image()).decode("ascii")
        with patch.object(api.model, "predict", side_effect=RuntimeError("private detail")):
            with self.assertLogs(api.logger, level="ERROR"):
                with self.assertRaises(HTTPException) as caught:
                    api.predict(api.PredictionRequest(image=encoded))
        self.assertEqual(caught.exception.status_code, 500)
        self.assertEqual(caught.exception.detail, "Prediction failed")


if __name__ == "__main__":
    unittest.main()
