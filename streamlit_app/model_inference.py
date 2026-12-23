"""
Model loading, input validation, Phase 5 preprocessing, and XGBoost inference
for the RetailScope Streamlit application.

Strictly reproduces Phase 5 (notebooks/05_xgboost_classification.ipynb):
- Uses only the already-trained XGBClassifier (models/xgboost_loss_prediction.json).
- Uses the exact 198 encoded columns (models/xgboost_feature_columns.txt).
- Computes loss_score = 1.0 - P(Profitable).
- Applies the frozen 0.80 decision threshold (loss_score >= 0.80 -> 0 Loss-making).
"""

import math
import pandas as pd
from xgboost import XGBClassifier

from config import (
    CATEGORICAL_FEATURES,
    FEATURE_COLUMNS_PATH,
    FROZEN_LOSS_THRESHOLD,
    MODEL_PATH,
    NUMERICAL_FEATURES,
)


def load_feature_columns(feature_columns_path=FEATURE_COLUMNS_PATH):
    """Load the exact 198 encoded feature column names from Phase 5."""
    if not feature_columns_path.exists():
        raise FileNotFoundError(
            "Feature columns file not found at: " + str(feature_columns_path)
        )

    raw_text = feature_columns_path.read_text(encoding="utf-8")
    raw_lines = raw_text.splitlines()

    feature_columns = []
    for line in raw_lines:
        cleaned_line = line.strip()
        if cleaned_line != "":
            feature_columns.append(cleaned_line)

    if len(feature_columns) != 198:
        raise ValueError(
            "Expected 198 encoded feature columns, but found "
            + str(len(feature_columns))
            + "."
        )

    return feature_columns


def load_xgboost_model(model_path=MODEL_PATH):
    """Load the pre-trained Phase 5 XGBClassifier without retraining."""
    if not model_path.exists():
        raise FileNotFoundError(
            "Trained XGBoost model file not found at: " + str(model_path)
        )

    model = XGBClassifier()
    model.load_model(str(model_path))

    if getattr(model, "n_features_in_", None) != 198:
        raise ValueError(
            "Expected loaded XGBoost model to have 198 input features, but found "
            + str(getattr(model, "n_features_in_", None))
            + "."
        )

    model_classes = list(getattr(model, "classes_", []))
    if model_classes != [0, 1]:
        raise ValueError(
            "Expected model classes [0, 1], but found " + str(model_classes) + "."
        )

    return model


def validate_order_inputs(order_inputs):
    """Validate all 14 approved input features and return a clean dictionary."""
    if not isinstance(order_inputs, dict):
        raise ValueError("Order inputs must be provided as a dictionary.")

    required_features = []
    for col in NUMERICAL_FEATURES:
        required_features.append(col)
    for col in CATEGORICAL_FEATURES:
        required_features.append(col)

    for feature_name in required_features:
        if feature_name not in order_inputs:
            raise ValueError("Missing required input feature: " + feature_name)

    validated = {}

    # Validate numerical features
    for num_col in NUMERICAL_FEATURES:
        raw_val = order_inputs[num_col]
        if raw_val is None:
            raise ValueError("Missing value for " + num_col + ". Please enter a valid number.")
        if isinstance(raw_val, bool):
            raise ValueError(num_col + " must be a valid number, not a boolean.")
        try:
            num_val = float(raw_val)
        except (TypeError, ValueError):
            raise ValueError(num_col + " must be a valid number.")

        if math.isnan(num_val) or math.isinf(num_val):
            raise ValueError(num_col + " cannot be NaN or infinite.")

        if num_col == "Sales":
            if num_val <= 0.0:
                raise ValueError("Sales must be greater than 0.")
            validated[num_col] = num_val
        elif num_col == "Quantity":
            if num_val < 1 or num_val != int(num_val):
                raise ValueError("Quantity must be a whole integer of at least 1.")
            validated[num_col] = int(num_val)
        elif num_col == "Discount":
            if num_val < 0.0 or num_val > 0.90:
                raise ValueError("Discount must be between 0.00 and 0.90.")
            validated[num_col] = num_val
        elif num_col == "Order Year":
            if num_val < 2011 or num_val > 2030 or num_val != int(num_val):
                raise ValueError("Order Year must be a whole integer between 2011 and 2030.")
            validated[num_col] = int(num_val)
        elif num_col == "Order Month":
            if num_val < 1 or num_val > 12 or num_val != int(num_val):
                raise ValueError("Order Month must be a whole integer between 1 and 12.")
            validated[num_col] = int(num_val)
        elif num_col == "Order Quarter":
            if num_val < 1 or num_val > 4 or num_val != int(num_val):
                raise ValueError("Order Quarter must be a whole integer between 1 and 4.")
            validated[num_col] = int(num_val)

    # Validate categorical features (non-empty strings; unseen categories handled by reindex)
    for cat_col in CATEGORICAL_FEATURES:
        raw_cat = order_inputs[cat_col]
        if raw_cat is None or not isinstance(raw_cat, str):
            raise ValueError(cat_col + " must be a non-empty text value.")
        cleaned_cat = raw_cat.strip()
        if cleaned_cat == "":
            raise ValueError(cat_col + " cannot be empty.")
        validated[cat_col] = cleaned_cat

    return validated


def preprocess_order_inputs(validated_inputs, training_feature_columns):
    """
    Reproduce exact Phase 5 one-hot encoding and 198-column alignment.
    Unseen categorical values automatically produce all-zero dummy columns.
    """
    selected_features = []
    for col in NUMERICAL_FEATURES:
        selected_features.append(col)
    for col in CATEGORICAL_FEATURES:
        selected_features.append(col)

    input_df = pd.DataFrame([validated_inputs])
    encoded_df = pd.get_dummies(
        input_df[selected_features],
        columns=CATEGORICAL_FEATURES,
        dtype=int,
    )
    aligned_df = encoded_df.reindex(columns=training_feature_columns, fill_value=0)

    if aligned_df.shape != (1, 198):
        raise ValueError(
            "Expected aligned input shape (1, 198), got " + str(aligned_df.shape)
        )

    if list(aligned_df.columns) != training_feature_columns:
        raise ValueError("Aligned feature columns do not match training feature order.")

    return aligned_df


def predict_order_line(
    order_inputs,
    model=None,
    training_feature_columns=None,
    threshold=FROZEN_LOSS_THRESHOLD,
):
    """Run validation, Phase 5 preprocessing, XGBoost inference, and 0.80 threshold rule."""
    validated_inputs = validate_order_inputs(order_inputs)

    if training_feature_columns is None:
        training_feature_columns = load_feature_columns()

    if model is None:
        model = load_xgboost_model()

    aligned_df = preprocess_order_inputs(validated_inputs, training_feature_columns)

    # Class 1 = Profitable; Loss-making score = 1.0 - P(Profitable)
    probabilities = model.predict_proba(aligned_df)
    prob_profitable = float(probabilities[0, 1])
    loss_score = 1.0 - prob_profitable

    if loss_score >= threshold:
        predicted_class = 0
        predicted_label = "LOSS-MAKING"
    else:
        predicted_class = 1
        predicted_label = "PROFITABLE"

    result = {
        "predicted_class": predicted_class,
        "predicted_label": predicted_label,
        "loss_score": loss_score,
        "profitable_score": prob_profitable,
        "threshold": threshold,
        "encoded_feature_count": int(aligned_df.shape[1]),
        "aligned_columns_match": list(aligned_df.columns) == training_feature_columns,
    }
    return result
