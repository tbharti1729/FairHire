"""API routes for FairHire."""

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from app.core.config import data_store
from app.core.errors import DatasetValidationError, ModelTrainingError
from app.services.data_service import parse_csv
from app.services.model_service import (
    train_model,
    predict,
    calculate_selection_rates,
)

router = APIRouter()


# Request/Response models
class UploadResponse(BaseModel):
    message: str
    rows: int
    columns: int


class BiasMetricsResponse(BaseModel):
    gender_bias: dict[str, float]
    college_bias: dict[str, float]


class SimulateRequest(BaseModel):
    name: str
    gender: str
    college_tier: int
    experience: float


class SimulateResponse(BaseModel):
    original_result: int
    modified_result: int
    bias_detected: bool


@router.post("/upload", response_model=UploadResponse)
async def upload_dataset(file: UploadFile = File(...)):
    """Upload and store CSV dataset."""
    try:
        if not file.filename or not file.filename.lower().endswith(".csv"):
            raise HTTPException(status_code=400, detail="Please upload a valid CSV file")

        contents = await file.read()
        csv_string = contents.decode("utf-8")
        df = parse_csv(csv_string)
        data_store.set_dataset(df)
        return UploadResponse(
            message="Dataset uploaded successfully",
            rows=len(df),
            columns=len(df.columns),
        )
    except DatasetValidationError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="CSV file must be UTF-8 encoded")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/bias-metrics", response_model=BiasMetricsResponse)
async def get_bias_metrics():
    """Get bias analysis from dataset."""
    if not data_store.is_loaded():
        raise HTTPException(
            status_code=404,
            detail="Dataset not loaded. Please upload a dataset first.",
        )

    df = data_store.get_dataset()
    gender_rates, college_rates = calculate_selection_rates(df)

    return BiasMetricsResponse(
        gender_bias=gender_rates,
        college_bias=college_rates,
    )


@router.post("/simulate", response_model=SimulateResponse)
async def run_simulation(request: SimulateRequest):
    """Run simulation with gender flipping."""
    if not data_store.is_loaded():
        raise HTTPException(
            status_code=404,
            detail="Dataset not loaded. Please upload a dataset first.",
        )

    if request.gender not in {"Male", "Female"}:
        raise HTTPException(status_code=400, detail="gender must be Male or Female")

    if request.college_tier not in {1, 2, 3}:
        raise HTTPException(status_code=400, detail="college_tier must be 1, 2, or 3")

    df = data_store.get_dataset()
    try:
        model = train_model(df)

        original = predict(
            model,
            request.gender,
            request.college_tier,
            float(request.experience),
        )

        flipped_gender = "Female" if request.gender == "Male" else "Male"
        modified = predict(
            model,
            flipped_gender,
            request.college_tier,
            float(request.experience),
        )
    except ModelTrainingError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return SimulateResponse(
        original_result=original,
        modified_result=modified,
        bias_detected=original != modified,
    )


@router.get("/fix-suggestions", response_model=list[str])
async def get_fix_suggestions():
    """Get suggestions to fix bias."""
    return [
        "Remove name feature to prevent gender bias",
        "Normalize college tier importance",
        "Apply fairness-aware reweighting",
    ]


@router.post("/clear")
async def clear_dataset():
    """Clear the dataset (for testing purposes)."""
    data_store.clear_dataset()
    return {"status": "cleared"}


