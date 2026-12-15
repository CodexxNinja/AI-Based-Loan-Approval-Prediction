"""Inference helpers wrapping the existing trained loan approval model."""

from typing import Any

from .preprocessing import LoanModelArtifacts, prepare_feature_dataframe


def predict_loan_application(
    payload: dict[str, Any],
    artifacts: LoanModelArtifacts,
) -> dict[str, Any]:
    """Run inference using the trained RandomForest model with corrected non-default mapping.

    In dataset/train.csv, loan_status=0 indicates non-default (lower risk) and loan_status=1
    indicates default (higher risk).
    """
    input_df = prepare_feature_dataframe(payload, artifacts)
    prediction = artifacts.model.predict(input_df)
    class_probs = artifacts.model.predict_proba(input_df)[0]
    approval_probability = float(class_probs[0])
    default_probability = float(class_probs[1])

    raw_class = int(prediction[0])
    if raw_class == 0:
        result = "Loan Approved"
        status_color = "#10b981"
    else:
        result = "Loan Rejected"
        status_color = "#f43f5e"

    return {
        "prediction": result,
        "raw_class": raw_class,
        "approval_probability": approval_probability,
        "default_probability": default_probability,
        "probability_percentage": round(approval_probability * 100, 2),
        "status_color": status_color,
    }
