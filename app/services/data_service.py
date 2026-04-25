"""Dataset handling and validation."""

import pandas as pd
from io import StringIO
from app.core.errors import DatasetValidationError


REQUIRED_COLUMNS = {"name", "gender", "college_tier", "experience", "selected"}


def validate_dataset(df: pd.DataFrame) -> None:
    """Validate dataset has required columns and correct types."""
    # Check required columns exist
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise DatasetValidationError(
            f"Missing required columns: {missing_columns}"
        )
    
    if df.empty:
        raise DatasetValidationError("Dataset is empty")

    # Validate gender column
    valid_genders = {"Male", "Female"}
    invalid_genders = set(df["gender"].astype(str).str.strip().unique()) - valid_genders
    if invalid_genders:
        raise DatasetValidationError(
            f"Invalid gender values: {invalid_genders}. Must be Male or Female"
        )
    
    # Validate college_tier column
    college_tier_series = pd.to_numeric(df["college_tier"], errors="coerce")
    if college_tier_series.isnull().any():
        raise DatasetValidationError("college_tier column must contain numeric values 1, 2, or 3")

    valid_tiers = {1, 2, 3}
    invalid_tiers = set(college_tier_series.astype(int).unique()) - valid_tiers
    if invalid_tiers:
        raise DatasetValidationError(
            f"Invalid college_tier values: {invalid_tiers}. Must be 1, 2, or 3"
        )
    
    # Validate experience column is numeric
    experience_series = pd.to_numeric(df["experience"], errors="coerce")
    if experience_series.isnull().any():
        raise DatasetValidationError(
            "experience column must be numeric"
        )
    
    # Validate selected column is binary
    selected_series = pd.to_numeric(df["selected"], errors="coerce")
    if selected_series.isnull().any():
        raise DatasetValidationError("selected column must contain only 0 or 1")

    valid_selected = {0, 1}
    invalid_selected = set(selected_series.astype(int).unique()) - valid_selected
    if invalid_selected:
        raise DatasetValidationError(
            f"Invalid selected values: {invalid_selected}. Must be 0 or 1"
        )

    # Normalize validated columns to stable types used in modeling.
    df["gender"] = df["gender"].astype(str).str.strip()
    df["college_tier"] = college_tier_series.astype(int)
    df["experience"] = experience_series.astype(float)
    df["selected"] = selected_series.astype(int)


def parse_csv(contents: str) -> pd.DataFrame:
    """Parse CSV string to DataFrame."""
    try:
        df = pd.read_csv(StringIO(contents))
        validate_dataset(df)
        return df
    except pd.errors.ParserError as e:
        raise DatasetValidationError(f"Failed to parse CSV: {str(e)}")
    except DatasetValidationError:
        raise
    except Exception as e:
        raise DatasetValidationError(f"Dataset validation error: {str(e)}")

