# Troubleshooting

| Symptom | What to check |
| --- | --- |
| pip installation fails | Check Python version, OS architecture and the first dependency error. Use a fresh virtual environment and compatible package versions. |
| Model cannot load | Verify export format, TensorFlow/Keras compatibility and file paths. Start the original backend from backend/. |
| Shape mismatch | Inspect model.input_shape and match image dimensions and channels. |
| Wrong labels | Preserve the exported label order and verify output count. |
| Poor predictions | Check normalization, data balance, held-out examples and background bias. |
| Camera unavailable | Use localhost or HTTPS, grant permission, check whether another app uses the camera. |
| Failed to fetch | Check API URL, /health, browser network console, HTTPS and CORS. |
| Timeout | Check backend logs, model startup, cold starts and resource limits. Test one request at a time. |
| HTTP 400 | Check that the image is valid standard Base64 or an image data URL and that it decodes to a supported image. |
| HTTP 413 | Reduce the decoded image to at most 2 MiB and 12 million pixels. |
| HTTP 500 | Inspect server logs locally for model failures; the response intentionally omits internal exception details. |

## Upload regression checks

From the repository root, with the backend dependencies installed, run:

```sh
python -m unittest discover -s backend -p "test_*.py" -v
```

These tests stub model loading and cover image validation, preprocessing and sanitized failures. They do not establish classifier accuracy or deployment readiness.

## Debug systematically
Reproduce the error, isolate frontend from backend using /docs, inspect the first relevant log, change one thing at a time and retest. Share sanitized logs with an AI assistant using the [debugging prompt](AI_PROMPTS.md). Do not share credentials or personal images.

## Reference project limitations
VisionLens is a learning prototype, not a validated classifier. It always chooses a trained class, even for unfamiliar images. Its original labels include gender-related categories that cannot reliably establish someone's gender from appearance. Prefer object-based classes in your own project. The reference API accepts public cross-origin requests without credentials and limits decoded image size and pixel count. These checks happen after the JSON body is parsed; a hosting-level request-body limit, concurrency controls and rate limiting are still needed for a public production service. Camera frames are sent to the backend, so avoid sensitive images.
