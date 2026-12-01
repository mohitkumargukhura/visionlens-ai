# Build your own image classifier

This independent tutorial uses fruit classification as an example. You do not need the original VisionLens dataset or model.

## 1. Define the task
Choose visually distinguishable classes, such as apple, banana and orange. Classification assigns a label to an entire image; it does not locate objects. Install Git, Python 3.11 and a code editor. Use a modern browser.

## 2. Prepare data
Find images at [Kaggle](https://www.kaggle.com/datasets) or take your own. Check the dataset license and record its URL and attribution. Avoid private or identifying photos. Organize images in separate class folders. Use varied lighting, angles and backgrounds, with roughly balanced classes. Remove duplicates and reserve a separate test set before training; keep near-duplicate images in the same split.

## 3. Train
Open [Teachable Machine](https://teachablemachine.withgoogle.com/), choose Image Project and Standard Image Model, rename classes, upload training images to the corresponding classes and click Train Model. Start with default settings. Preview predictions using unseen images, not training examples. Record correct and incorrect predictions per class and investigate background shortcuts. If results are poor, improve data before tuning training settings.

## 4. Export
Choose Export Model, TensorFlow, Keras (if offered), and download the model. Extract keras_model.h5 and labels.txt. If export options differ, adapt the backend to the actual format rather than renaming files. Keep labels in model output order. Verify the dataset and model licenses before publishing either.

## 5. Build the application
Create this structure:
```
my-classifier/
  backend/
    app.py
    requirements.txt
    models/
      keras_model.h5
      labels.txt
  frontend/
    index.html
```
Use the [AI prompts](AI_PROMPTS.md) to generate code in small steps. The backend loads the model once, accepts an image, converts it to RGB, resizes to the expected input shape, applies the training-compatible normalization, runs inference and maps scores to labels. For the original VisionLens export the input is 224 × 224 RGB and normalization is pixel / 127.5 - 1; verify these against your own export. The frontend captures a frame only after permission, sends it to the API and displays the result. Prefer a file upload for initial tests.

## 6. Connect and test
Follow [local setup](DEPLOYMENT.md). Use /docs to test the API before connecting the browser. Test each class, unseen backgrounds, invalid inputs, denied camera permissions and backend outages. A high score is not proof of correctness; consider an uncertain result for low scores, calibrated on held-out data. Do not use this demo for consequential decisions or inferring personal traits.

## 7. Publish
Follow the deployment guide. Explain your dataset, model, limitations, privacy behavior and how to run the project in your README. Never commit credentials or private training images. Keep a record of dependencies and test results. See [troubleshooting](TROUBLESHOOTING.md).
