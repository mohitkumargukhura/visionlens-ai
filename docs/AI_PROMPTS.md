# AI-assisted development prompts

Use these with a coding assistant of your choice. Replace bracketed values. Review generated code, run it locally and ask for explanations; do not assume it works.

## Planning
```text
I am a beginner building an image classifier for [classes] using a Teachable Machine export [format]. Explain the architecture, prerequisites, file structure and API contract. Break the work into small testable steps. Ask about unknown model input shape, preprocessing and output labels instead of guessing.
```

## Backend
```text
Generate a minimal FastAPI backend for my Keras image classifier. My model and labels are in backend/models. Use paths relative to app.py. Verify input shape, normalization and label order from my export details [details]. Provide GET /health, GET /labels and POST /predict accepting JSON with an image field containing base64 or a data URL. Return prediction, confidence and per-class scores; document their units. Validate image type and size, handle malformed input with 4xx errors, avoid exposing stack traces, restrict CORS to my frontend origin and do not store images. Provide compatible pinned dependencies for Python [version], explain each file and include a small API test. Do not claim tests passed unless run.
```

## Frontend
```text
Build a responsive HTML/CSS/JavaScript interface for my classifier using this API contract: [paste contract]. Include image upload, optional camera start/stop, preview, prediction scores and clear error states. Ask permission before camera access, explain that frames are sent to the server, stop media tracks when finished, prevent overlapping requests and use textContent for untrusted labels. Make the API URL configurable. Explain how to run and test locally.
```

## Debugging
```text
Here is my error, environment, relevant code and reproduction steps: [paste sanitized details]. Identify the likely cause, propose the smallest fix, explain why it works and give a verification command. Do not invent logs or rewrite unrelated files.
```

## Deployment
```text
Help deploy my static frontend to Vercel and Python FastAPI backend to Render. Use my actual repository structure and dependency versions [details]. Explain build/start commands, environment variables, HTTPS, CORS, health checks, resource limits and how to verify the deployed API. Flag any assumptions and do not promise free hosting.
```

## Learning check
Ask the assistant to explain preprocessing, tensors, inference, HTTP requests and errors in plain language. Try changing a class or adding a test yourself. Never paste secrets or private images into an AI assistant.
