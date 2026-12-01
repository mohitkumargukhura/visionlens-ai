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
| HTTP 500 | Inspect server logs locally; check image encoding, model files and dependencies. |

## Debug systematically
Reproduce the error, isolate frontend from backend using /docs, inspect the first relevant log, change one thing at a time and retest. Share sanitized logs with an AI assistant using the [debugging prompt](AI_PROMPTS.md). Do not share credentials or personal images.

## Reference project limitations
VisionLens is a learning prototype, not a validated classifier. It always chooses a trained class, even for unfamiliar images. Its original labels include gender-related categories that cannot reliably establish someone's gender from appearance. Prefer object-based classes in your own project. The reference API has broad CORS and no documented upload limits or rate limiting; do not treat it as production-ready. Camera frames are sent to the backend, so avoid sensitive images.
