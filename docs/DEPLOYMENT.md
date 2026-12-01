# Local setup and deployment

## Run the reference project locally
Install Git and Python 3.11 (the repository specifies 3.11.9).
```bash
git clone https://github.com/mohitkumargukhura/visionlens-ai.git
cd visionlens-ai
python -m venv .venv
```
Activate on Windows PowerShell: ` .\.venv\Scripts\Activate.ps1 ` (without surrounding spaces); on macOS/Linux: `source .venv/bin/activate`.

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/health and http://127.0.0.1:8000/docs. In a local copy of frontend/index.html replace the hosted API base URL with http://127.0.0.1:8000. In another terminal from the repository root:
```bash
python -m http.server 5500 --directory frontend
```
Open http://localhost:5500. Camera access generally requires localhost or HTTPS. The original demo sends camera frames to the configured backend; use non-sensitive test images and stop the camera by closing the page.

## Deploy your own version
Push your project to GitHub after checking licenses and excluding secrets. On [Render](https://render.com/) create a Python web service connected to your repository. With repository root as working directory, use build command `cd backend && pip install -r requirements.txt` and start command `cd backend && uvicorn app:app --host 0.0.0.0 --port $PORT`. The reference repository also includes render.yaml. Verify /health and /docs on the resulting HTTPS URL.

On [Vercel](https://vercel.com/) import your repository, choose frontend as root directory and deploy as a static site (no framework or build command needed). Set the frontend API URL to your backend HTTPS URL before deploying. Restrict CORS in your own backend to the deployed frontend origin. Redeploy after configuration changes.

Check camera permissions, network requests, prediction results and error states on the deployed site. Hosting quotas, pricing, cold starts and memory limits vary; TensorFlow may exceed small service limits. Check current provider documentation. These instructions are based on repository configuration, not a newly verified deployment.
