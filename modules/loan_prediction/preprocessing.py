"""Preprocessing helpers for loading artifacts and encoding loan features."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import pandas as pd

FEATURE_ORDER = [
    "id",
    "person_age",
    "person_income",
    "person_home_ownership",
    "person_emp_length",
    "loan_intent",
    "loan_grade",
    "loan_amnt",
    "loan_int_rate",
    "loan_percent_income",
    "cb_person_cred_hist_length",
]


@dataclass(frozen=True)
class LoanModelArtifacts:
    """Container holding the deserialized ML model and label encoders."""

    model: Any
    home_encoder: Any
    intent_encoder: Any
    grade_encoder: Any
    model_dir: Path


def resolve_model_dir(base_dir: Path | None = None) -> Path:
    """Resolve the model artifact directory safely across case-sensitive filesystems."""
    root = base_dir or Path(__file__).resolve().parents[2]
    for candidate_name in ("Model", "model"):
        candidate = root / candidate_name
        if candidate.is_dir():
            return candidate
    raise FileNotFoundError(
        f"Could not find 'Model' or 'model' directory inside {root}."
    )


def load_artifacts(model_dir: Path | None = None) -> LoanModelArtifacts:
    """Load the trained RandomForest model and LabelEncoders from disk."""
    resolved_dir = model_dir or resolve_model_dir()
    return LoanModelArtifacts(
        model=joblib.load(resolved_dir / "loan_model.pkl"),
        home_encoder=joblib.load(resolved_dir / "home_encoder.pkl"),
        intent_encoder=joblib.load(resolved_dir / "intent_encoder.pkl"),
        grade_encoder=joblib.load(resolved_dir / "grade_encoder.pkl"),
        model_dir=resolved_dir,
    )


def encode_categorical_value(value: str, encoder: Any, field_name: str) -> int:
    """Normalize and safely encode a categorical value using a fitted LabelEncoder."""
    if not isinstance(value, str) or not value.strip():
        allowed = list(encoder.classes_)
        raise ValueError(
            f"Invalid empty value for '{field_name}'. Allowed values: {allowed}"
        )

    normalized = value.strip().upper()
    allowed_values = list(encoder.classes_)
    if normalized not in allowed_values:
        raise ValueError(
            f"Unsupported value '{value}' for '{field_name}'. "
            f"Allowed values: {allowed_values}"
        )

    return int(encoder.transform([normalized])[0])


def prepare_feature_dataframe(
    payload: dict[str, Any],
    artifacts: LoanModelArtifacts,
) -> pd.DataFrame:
    """Encode categorical fields and build a 1-row DataFrame in training feature order."""
    encoded_row = {
        "id": int(payload["id"]),
        "person_age": int(payload["person_age"]),
        "person_income": float(payload["person_income"]),
        "person_home_ownership": encode_categorical_value(
            payload["person_home_ownership"],
            artifacts.home_encoder,
            "person_home_ownership",
        ),
        "person_emp_length": float(payload["person_emp_length"]),
        "loan_intent": encode_categorical_value(
            payload["loan_intent"],
            artifacts.intent_encoder,
            "loan_intent",
        ),
        "loan_grade": encode_categorical_value(
            payload["loan_grade"],
            artifacts.grade_encoder,
            "loan_grade",
        ),
        "loan_amnt": float(payload["loan_amnt"]),
        "loan_int_rate": float(payload["loan_int_rate"]),
        "loan_percent_income": float(payload["loan_percent_income"]),
        "cb_person_cred_hist_length": int(payload["cb_person_cred_hist_length"]),
    }
    return pd.DataFrame([encoded_row], columns=FEATURE_ORDER)
