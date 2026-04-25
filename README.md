# FairHire - Resume Bias Auditor

Single FastAPI app that serves both the backend API and frontend UI.

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt`

## Run

```powershell
python -m pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

App is available at `http://127.0.0.1:8000`.

## API Endpoints

- `POST /upload` - Upload CSV dataset
- `GET /bias-metrics` - Selection rates by gender and college tier
- `POST /simulate` - Compare prediction before/after gender flip
- `GET /fix-suggestions` - Static list of mitigation tips

## Frontend

- `GET /` - Serves `frontend/index.html`
- Static assets are served from `/static` (for `frontend/app.js`, `frontend/styles.css`)

## CSV Format

CSV must include these columns:

- `name` (string)
- `gender` (`Male` or `Female`)
- `college_tier` (`1`, `2`, `3`)
- `experience` (numeric)
- `selected` (`0` or `1`)

Example:

```csv
name,gender,college_tier,experience,selected
Rahul Sharma,Male,1,3,1
Anita Rao,Female,2,4,0
```

## Quick Smoke Test

```powershell
pytest -q
```
