"""Machine learning model training and prediction."""

import pandas as pd
from sklearn.linear_model import LogisticRegression
from app.core.errors import ModelTrainingError


def train_model(df: pd.DataFrame) -> LogisticRegression:
    """Train logistic regression model on dataset."""
    try:
        if df["selected"].nunique() < 2:
            raise ModelTrainingError("Model requires at least two classes in selected column")

        # Prepare features and target
        X = df[["gender", "college_tier", "experience"]].copy()
        y = df["selected"]
        
        # Encode gender: Male=1, Female=0
        X["gender"] = X["gender"].map({"Male": 1, "Female": 0})
        
        # Train model
        model = LogisticRegression(random_state=42, max_iter=1000)
        model.fit(X, y)
        
        return model
    except Exception as e:
        raise ModelTrainingError(f"Failed to train model: {str(e)}")


def predict(model: LogisticRegression, gender: str, college_tier: int, experience: float) -> int:
    """Make prediction with model."""
    if gender not in {"Male", "Female"}:
        raise ModelTrainingError("gender must be Male or Female")

    # Encode gender: Male=1, Female=0
    gender_encoded = 1 if gender == "Male" else 0
    
    X = pd.DataFrame(
        [[gender_encoded, college_tier, experience]],
        columns=["gender", "college_tier", "experience"],
    )
    prediction = model.predict(X)[0]
    
    return int(prediction)


def calculate_selection_rates(df: pd.DataFrame) -> tuple[dict[str, float], dict[str, float]]:
    """Calculate selection rates by gender and college tier."""
    # Selection rate by gender
    gender_rates = {}
    for gender in ["Male", "Female"]:
        gender_data = df[df["gender"] == gender]
        rate = gender_data["selected"].mean() if len(gender_data) > 0 else 0.0
        gender_rates[gender] = round(rate, 2)
    
    # Selection rate by college tier
    college_rates = {}
    for tier in [1, 2, 3]:
        tier_data = df[df["college_tier"] == tier]
        rate = tier_data["selected"].mean() if len(tier_data) > 0 else 0.0
        college_rates[f"Tier{tier}"] = round(rate, 2)
    
    return gender_rates, college_rates


def calculate_bias_score(gender_rates: dict, college_rates: dict) -> float:
    """Calculate bias score based on variance in selection rates."""
    all_rates = list(gender_rates.values()) + list(college_rates.values())
    
    # Bias score: variance of selection rates
    if len(all_rates) > 0:
        mean_rate = sum(all_rates) / len(all_rates)
        variance = sum((r - mean_rate) ** 2 for r in all_rates) / len(all_rates)
        bias_score = round(variance, 2)
    else:
        bias_score = 0.0
    
    return bias_score

