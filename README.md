# FairHire — Hiring Bias Analysis Dashboard

FairHire is a machine learning-based application that analyzes hiring datasets to identify differences in candidate selection rates across demographic and educational groups.

It provides an interactive dashboard for exploring hiring patterns and a counterfactual simulation to examine whether changing a candidate's gender affects the model's prediction.

> **Project status:** Prototype / Academic Project  
> FairHire is an exploratory bias-analysis tool, not a certified fairness assessment system or a production hiring solution.

## 1. Problem Statement

Hiring decisions can be influenced by factors such as gender, educational background, and professional experience.

When these factors contribute to unequal selection outcomes, organizations may overlook qualified candidates and reinforce existing disparities.

FairHire explores how machine learning and data analysis can help identify such patterns in hiring datasets.

## 2. Key Features

- **CSV Dataset Upload:** Upload candidate data for analysis.
- **Hiring Pattern Analysis:** Calculate selection rates across gender and college-tier groups.
- **Interactive Dashboard:** Visualize group-level selection rates using charts.
- **Counterfactual Simulation:** Compare model predictions for a candidate before and after changing the gender attribute.
- **Input Validation:** Validate uploaded datasets and candidate attributes.
- **Hiring Recommendations:** Display predefined suggestions for improving hiring practices.

## 3. How It Works

1. **Upload:** Provide a CSV file containing candidate attributes and hiring outcomes.
2. **Validate:** The backend checks required columns, data types, and permitted values.
3. **Analyze:** Calculate selection rates across gender and college-tier groups.
4. **Train and Predict:** Use Logistic Regression to model hiring outcomes.
5. **Simulate:** Change a candidate's gender while keeping other attributes constant and compare the resulting predictions.
6. **Visualize:** Display analysis results through the dashboard.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Visualization | Chart.js |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| Model | Logistic Regression |
| Data Processing | Pandas, NumPy |
| Testing | Pytest, HTTPX |

## 5. Dataset Format

FairHire accepts CSV datasets containing the following columns:

| Column | Description | Expected Values |
|---|---|---|
| `name` | Candidate identifier | Text |
| `gender` | Candidate gender | Male / Female |
| `college_tier` | College classification | 1 / 2 / 3 |
| `experience` | Professional experience | Numeric |
| `selected` | Hiring outcome | 0 / 1 |

**Example:**

```csv
name,gender,college_tier,experience,selected
Candidate_1,Male,1,3,1
Candidate_2,Female,2,2,0
Candidate_3,Male,3,4,1
Candidate_4,Female,1,1,0
```

- `selected = 1`: Candidate selected.
- `selected = 0`: Candidate not selected.

The dataset must contain valid values for all required columns and at least two outcome classes for model training.

## 6. API Endpoints

Base URL: `http://localhost:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the dashboard |
| GET | `/health` | Checks backend availability |
| POST | `/upload` | Uploads and validates a CSV dataset |
| GET | `/bias-metrics` | Retrieves gender and college-tier selection rates |
| POST | `/simulate` | Compares original and gender-flipped predictions |
| GET | `/fix-suggestions` | Retrieves predefined improvement suggestions |
| POST | `/clear` | Clears the currently loaded dataset |

Interactive API documentation is available at:

`http://localhost:8000/docs`

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/tbharti1729/FairHire.git
cd FairHire
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open the dashboard:

`http://127.0.0.1:8000`

### Step 5: Run Tests

```bash
python -m pytest -v
```

## 8. Project Structure

```text
FairHire/
│
├── app/
│   ├── main.py
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py
│   │   └── errors.py
│   └── services/
│       ├── data_service.py
│       └── model_service.py
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   └── package.json
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
└── README.md
```

## 9. Limitations

- Selection-rate differences indicate statistical disparities; they do not independently establish discrimination.
- Gender-flip simulation measures model prediction sensitivity, not real-world causal discrimination.
- Logistic Regression predictions depend on the quality and representativeness of the uploaded data.
- The application currently uses in-memory dataset storage; uploaded data is not persisted in a database.
- The current prototype does not implement established fairness metrics such as demographic parity difference, disparate impact ratio, or equal opportunity difference.
- The tool should not be used to make actual hiring decisions.

## 10. Future Improvements

- Implement established fairness metrics.
- Add fairness evaluation across multiple demographic groups.
- Improve counterfactual analysis and model explainability.
- Introduce persistent database storage.
- Expand automated unit and integration testing.
- Add bias mitigation techniques.
- Explore resume parsing and structured candidate data extraction using NLP.
- Improve deployment and application security.

## 11. Demo

**Video Demonstration:**  
https://youtu.be/arcf9uNSTNU

## 12. Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Submit a pull request.
