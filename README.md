# Cloud Native Resource Monitoring

Simple Flask app that visualizes CPU and memory using psutil and Plotly. Includes helper scripts to create an ECR repository (`ecr.py`) and deploy to EKS (`eks.py`).

Important notes before publishing:

- Replace the placeholder ECR image URI in `eks.py` by setting the `IMAGE_URI` environment variable to your repository (or edit the default). Do not keep someone else's AWS account id in the code.
- Remove or set `FLASK_DEBUG` to `False` before running in production. The app reads `FLASK_DEBUG` and `FLASK_RUN_HOST` from environment variables.
- This repository currently has no upstream license file. Add/choose a license before distributing.

Quickstart (local):

1. Create a virtual environment and install requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run locally:

```powershell
# optional: set debug for local dev
$env:FLASK_DEBUG = 'True'
python app.py
```

3. Build Docker image (example):

```powershell
docker build -t my-monitoring-app .
docker run -p 5000:5000 my-monitoring-app
```