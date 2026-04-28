FairHire – AI-Powered Bias Detection in Hiring

🧩 Problem

Hiring decisions are often influenced by hidden biases related to gender, college tier, or experience.

These biases:

Reduce fairness
Limit diversity
Lead to poor hiring decisions

Traditional systems don’t detect this.

💡 Solution

FairHire is an AI-driven system that:

Analyzes candidate data
Detects bias patterns in hiring decisions
Flags unfair trends
Provides explainable insights

⚙️ How It Works
Input dataset (candidate profiles + selection outcome)
Model analyzes patterns
Detects bias (e.g., gender or college preference)
Outputs:
Bias score
Affected groups
Explanation

🧠 Tech Stack
Frontend: Stitch UI
Backend: Python (Flask/FastAPI)
AI Model: Logistic Regression / ML Model
Deployment: Vercel / Render

📊 Example Output
Bias Detected: YES
Affected Group: Female Candidates
Bias Score: 0.78
Insight: Candidates from Tier-1 colleges were 2x more likely to be selected

📂 Dataset

Includes:

Name
Gender
College Tier
Experience
Selection Outcome

(Bias intentionally injected for model learning)

🛠️ Installation & Setup

1. Clone Repository
git clone (https://github.com/tbharti1729/FairHire)

2. Create Virtual Environment
python -m venv venv

Activate:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

3. Install Dependencies

pip install -r requirements.txt

4. Run the Backend
uvicorn app.main:app --host 0.0.0.0 --port 8000

🔌 API Usage
Base URL
http://localhost:8000

Endpoint
POST /analyze

Sample Request
{
  "gender": "female",
  "college_tier": 2,
  "experience": 3
}

Response
{
  "bias_detected": true,
  "bias_score": 0.81,
  "affected_group": "Female Candidates",
  "insight": "Lower selection rate compared to male candidates"
}

📊 Dataset

The project uses a synthetic dataset with intentionally injected bias patterns to:

Train the model
Validate bias detection accuracy

Attributes include:

Name
Gender
College Tier
Experience
Selection Outcome

🎥 Demo

Demo Video: (https://youtu.be/arcf9uNSTNU)

Include:

System walkthrough
API execution
Output explanation

📈 Future Improvements

Real-time hiring pipeline integration

Resume parsing using NLP

Bias mitigation suggestions (not just detection)

Dashboard for HR teams

⚠️ Limitations
Uses synthetic dataset (not real-world hiring data)

Bias detection is pattern-based, not causal

Model accuracy depends on dataset quality

🤝 Contribution

Contributions are welcome. Feel free to fork and improve.

📜 License

MIT License
