# FairHire Frontend

Modern, responsive UI for `FairHire - Resume Bias Auditor`.

## Features

- CSV upload and dataset analysis trigger
- Bias dashboard with bar charts
- Bias alert message based on gender selection rates
- Simulation form to test fairness sensitivity
- Results comparison table with warning highlight
- Fix suggestions list from backend

## Run

1. Start the backend (from project root):

```powershell
uvicorn app.main:app --reload
```

2. Start static frontend server (from `frontend` folder):

```powershell
python -m http.server 5500
```

3. Open:

- `http://127.0.0.1:5500`

Default API base URL in UI is `http://127.0.0.1:8000`.

