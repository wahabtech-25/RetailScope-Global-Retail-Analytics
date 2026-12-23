"""
RetailScope — Predictive Analytics Streamlit Application (Phase 4: Verified Application)

Purpose:
    Provides the RetailScope user interface for entering individual retail
    order-line attributes (14 approved features), validating inputs, running live
    XGBoost profitability predictions through model_inference.py using the frozen
    0.80 threshold, and resetting or updating values to test multiple orders.
"""

import streamlit as st

from config import (
    CATEGORY_OPTIONS,
    CATEGORY_SUBCATEGORY_MAP,
    COUNTRY_OPTIONS,
    DEFAULT_INPUTS,
    FROZEN_LOSS_THRESHOLD,
    MARKET_OPTIONS,
    ORDER_PRIORITY_OPTIONS,
    REGION_OPTIONS,
    SEGMENT_OPTIONS,
    SHIP_MODE_OPTIONS,
)
from model_inference import (
    load_feature_columns,
    load_xgboost_model,
    predict_order_line,
)
from styles import apply_retailscope_theme, render_header


def initialize_session_state():
    """Set default values and prediction state in st.session_state."""
    if "sales" not in st.session_state:
        st.session_state["sales"] = DEFAULT_INPUTS["sales"]
    if "quantity" not in st.session_state:
        st.session_state["quantity"] = DEFAULT_INPUTS["quantity"]
    if "discount" not in st.session_state:
        st.session_state["discount"] = DEFAULT_INPUTS["discount"]
    if "order_year" not in st.session_state:
        st.session_state["order_year"] = DEFAULT_INPUTS["order_year"]
    if "order_month" not in st.session_state:
        st.session_state["order_month"] = DEFAULT_INPUTS["order_month"]
    if "order_quarter" not in st.session_state:
        st.session_state["order_quarter"] = DEFAULT_INPUTS["order_quarter"]
    if "category" not in st.session_state:
        st.session_state["category"] = DEFAULT_INPUTS["category"]
    if "sub_category" not in st.session_state:
        st.session_state["sub_category"] = DEFAULT_INPUTS["sub_category"]
    if "segment" not in st.session_state:
        st.session_state["segment"] = DEFAULT_INPUTS["segment"]
    if "country" not in st.session_state:
        st.session_state["country"] = DEFAULT_INPUTS["country"]
    if "market" not in st.session_state:
        st.session_state["market"] = DEFAULT_INPUTS["market"]
    if "region" not in st.session_state:
        st.session_state["region"] = DEFAULT_INPUTS["region"]
    if "ship_mode" not in st.session_state:
        st.session_state["ship_mode"] = DEFAULT_INPUTS["ship_mode"]
    if "order_priority" not in st.session_state:
        st.session_state["order_priority"] = DEFAULT_INPUTS["order_priority"]
    if "latest_prediction" not in st.session_state:
        st.session_state["latest_prediction"] = None
    if "prediction_error" not in st.session_state:
        st.session_state["prediction_error"] = None
    if "predicted_inputs" not in st.session_state:
        st.session_state["predicted_inputs"] = None


def clear_prediction_state():
    """Clear any displayed prediction or error when inputs change or reset."""
    st.session_state["latest_prediction"] = None
    st.session_state["prediction_error"] = None
    st.session_state["predicted_inputs"] = None


def reset_form_inputs():
    """Reset all 14 input fields and clear any displayed prediction."""
    st.session_state["sales"] = DEFAULT_INPUTS["sales"]
    st.session_state["quantity"] = DEFAULT_INPUTS["quantity"]
    st.session_state["discount"] = DEFAULT_INPUTS["discount"]
    st.session_state["order_year"] = DEFAULT_INPUTS["order_year"]
    st.session_state["order_month"] = DEFAULT_INPUTS["order_month"]
    st.session_state["order_quarter"] = DEFAULT_INPUTS["order_quarter"]
    st.session_state["category"] = DEFAULT_INPUTS["category"]
    st.session_state["sub_category"] = DEFAULT_INPUTS["sub_category"]
    st.session_state["segment"] = DEFAULT_INPUTS["segment"]
    st.session_state["country"] = DEFAULT_INPUTS["country"]
    st.session_state["market"] = DEFAULT_INPUTS["market"]
    st.session_state["region"] = DEFAULT_INPUTS["region"]
    st.session_state["ship_mode"] = DEFAULT_INPUTS["ship_mode"]
    st.session_state["order_priority"] = DEFAULT_INPUTS["order_priority"]
    clear_prediction_state()


def build_order_inputs(
    sales_val,
    quantity_val,
    discount_val,
    order_year_val,
    order_month_val,
    order_quarter_val,
    category_val,
    sub_category_val,
    segment_val,
    country_val,
    market_val,
    region_val,
    ship_mode_val,
    order_priority_val,
):
    """Collect the 14 approved input values into one dictionary."""
    order_inputs = {
        "Sales": sales_val,
        "Quantity": quantity_val,
        "Discount": discount_val,
        "Order Year": order_year_val,
        "Order Month": order_month_val,
        "Order Quarter": order_quarter_val,
        "Category": category_val,
        "Sub-Category": sub_category_val,
        "Segment": segment_val,
        "Country": country_val,
        "Market": market_val,
        "Region": region_val,
        "Ship Mode": ship_mode_val,
        "Order Priority": order_priority_val,
    }
    return order_inputs


def get_loaded_artifacts():
    """Load and keep the trained XGBoost model and 198 feature columns in session_state."""
    if "xgb_model" not in st.session_state:
        st.session_state["xgb_model"] = load_xgboost_model()
    if "feature_columns" not in st.session_state:
        st.session_state["feature_columns"] = load_feature_columns()
    return st.session_state["xgb_model"], st.session_state["feature_columns"]


def render_prediction_result(prediction_result):
    """Display the actual XGBoost prediction in Section B with Green/Red styling."""
    pred_class = prediction_result["predicted_class"]
    pred_label = prediction_result["predicted_label"]
    loss_score = prediction_result["loss_score"]
    threshold = prediction_result["threshold"]

    if pred_class == 1:
        banner_class = "prediction-banner-profitable"
        title_class = "prediction-banner-title-profitable"
        interpretation_text = (
            "The model classifies this individual order line as PROFITABLE (Class = 1) "
            "because its estimated loss-making score ("
            + format(loss_score, ".4f")
            + ") is below the frozen 0.80 decision threshold."
        )
    else:
        banner_class = "prediction-banner-loss"
        title_class = "prediction-banner-title-loss"
        interpretation_text = (
            "The model classifies this individual order line as LOSS-MAKING (Class = 0) "
            "because its estimated loss-making score ("
            + format(loss_score, ".4f")
            + ") meets or exceeds the frozen 0.80 decision threshold. "
            "Consider reviewing discount or pricing terms before fulfillment."
        )

    banner_html = (
        '<div class="' + banner_class + '">'
        '<div class="' + title_class + '">' + pred_label + "</div>"
        '<div class="prediction-banner-sub">Class Value: ' + str(pred_class) + "</div>"
        "</div>"
    )
    st.markdown(banner_html, unsafe_allow_html=True)

    slots_html = (
        '<div class="result-slot">'
        '<div class="result-slot-label">Model-Estimated Loss Score</div>'
        '<div class="result-slot-value">' + format(loss_score, ".4f") + "</div>"
        "</div>"
        '<div class="result-slot">'
        '<div class="result-slot-label">Applied Decision Threshold</div>'
        '<div class="result-slot-value">' + format(threshold, ".2f") + "</div>"
        "</div>"
        '<div class="result-slot">'
        '<div class="result-slot-label">Business Interpretation</div>'
        '<div class="result-slot-value" style="font-weight: 500; font-size: 0.94rem;">'
        + interpretation_text
        + "</div>"
        "</div>"
    )
    st.markdown(slots_html, unsafe_allow_html=True)

    st.warning(
        "Important Note: The model-estimated loss score ("
        + format(loss_score, ".4f")
        + ") is a raw model output score and is not a calibrated real-world probability, "
        "because probability calibration has not been independently verified. "
        "This prediction applies to an individual order line only."
    )


def main():
    """Build and render the Phase 3 RetailScope Streamlit application."""
    st.set_page_config(
        page_title="RetailScope — Predictive Analytics",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    apply_retailscope_theme()
    render_header()
    initialize_session_state()

    # Load model artifacts safely before rendering controls
    artifact_load_error = None
    loaded_model = None
    loaded_feature_columns = None
    try:
        loaded_model, loaded_feature_columns = get_loaded_artifacts()
    except (FileNotFoundError, ValueError) as exc:
        artifact_load_error = str(exc)
    except Exception:
        artifact_load_error = (
            "Model files could not be loaded cleanly. "
            "Please check that the Phase 5 model artifacts exist and are readable."
        )

    # Main 2-column dashboard layout: Left = Order Input Form, Right = Prediction Result
    col_input, col_result = st.columns([1.45, 1.0], gap="large")

    # ------------------------------------------------------------------
    # SECTION A — ORDER INFORMATION (14 Approved Model Input Features)
    # ------------------------------------------------------------------
    with col_input:
        with st.container(border=True):
            st.markdown(
                '<div class="retailscope-section-title">Section A — Order Information</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="retailscope-caption">'
                "Enter the 14 approved order-line characteristics known at order entry. "
                "Identifiers and post-dispatch fields (such as Profit or Shipping Cost) are excluded."
                "</div>",
                unsafe_allow_html=True,
            )

            # Group 1: Numerical Order & Calendar Features (6 features)
            st.markdown(
                '<div class="retailscope-group-label">Transaction &amp; Calendar Details</div>',
                unsafe_allow_html=True,
            )
            num_col1, num_col2, num_col3 = st.columns(3)
            with num_col1:
                sales_val = st.number_input(
                    "Sales (USD)",
                    min_value=0.01,
                    max_value=50000.00,
                    step=10.00,
                    format="%.2f",
                    key="sales",
                    on_change=clear_prediction_state,
                )
            with num_col2:
                quantity_val = st.number_input(
                    "Quantity",
                    min_value=1,
                    max_value=50,
                    step=1,
                    key="quantity",
                    on_change=clear_prediction_state,
                )
            with num_col3:
                discount_val = st.number_input(
                    "Discount (0.00 to 0.90)",
                    min_value=0.00,
                    max_value=0.90,
                    step=0.05,
                    format="%.2f",
                    key="discount",
                    on_change=clear_prediction_state,
                )

            date_col1, date_col2, date_col3 = st.columns(3)
            with date_col1:
                order_year_val = st.number_input(
                    "Order Year",
                    min_value=2011,
                    max_value=2030,
                    step=1,
                    key="order_year",
                    on_change=clear_prediction_state,
                )
            with date_col2:
                order_month_val = st.selectbox(
                    "Order Month",
                    options=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
                    key="order_month",
                    on_change=clear_prediction_state,
                )
            with date_col3:
                order_quarter_val = st.selectbox(
                    "Order Quarter",
                    options=[1, 2, 3, 4],
                    key="order_quarter",
                    on_change=clear_prediction_state,
                )

            if order_year_val < 2011 or order_year_val > 2014:
                st.warning(
                    "Historical Data Limitation: The Phase 5 XGBoost model was trained on "
                    "2011–2012 data, validated on 2013, and tested on 2014. Order Year "
                    + str(int(order_year_val))
                    + " falls outside 2011–2014 and has not been independently validated."
                )

            # Group 2: Product & Customer Features (3 features)
            st.markdown(
                '<div class="retailscope-group-label">Product &amp; Customer Segment</div>',
                unsafe_allow_html=True,
            )
            prod_col1, prod_col2, prod_col3 = st.columns(3)
            with prod_col1:
                category_val = st.selectbox(
                    "Category",
                    options=CATEGORY_OPTIONS,
                    key="category",
                    on_change=clear_prediction_state,
                )

            valid_subcategories = CATEGORY_SUBCATEGORY_MAP[category_val]
            if st.session_state["sub_category"] not in valid_subcategories:
                st.session_state["sub_category"] = valid_subcategories[0]

            with prod_col2:
                sub_category_val = st.selectbox(
                    "Sub-Category",
                    options=valid_subcategories,
                    key="sub_category",
                    on_change=clear_prediction_state,
                )
            with prod_col3:
                segment_val = st.selectbox(
                    "Segment",
                    options=SEGMENT_OPTIONS,
                    key="segment",
                    on_change=clear_prediction_state,
                )

            # Group 3: Geography & Shipping Tiers (5 features)
            st.markdown(
                '<div class="retailscope-group-label">Geography &amp; Order Fulfillment</div>',
                unsafe_allow_html=True,
            )
            geo_col1, geo_col2, geo_col3 = st.columns(3)
            with geo_col1:
                market_val = st.selectbox(
                    "Market",
                    options=MARKET_OPTIONS,
                    key="market",
                    on_change=clear_prediction_state,
                )
            with geo_col2:
                region_val = st.selectbox(
                    "Region",
                    options=REGION_OPTIONS,
                    key="region",
                    on_change=clear_prediction_state,
                )
            with geo_col3:
                country_val = st.selectbox(
                    "Country",
                    options=COUNTRY_OPTIONS,
                    key="country",
                    on_change=clear_prediction_state,
                )

            ship_col1, ship_col2 = st.columns(2)
            with ship_col1:
                ship_mode_val = st.selectbox(
                    "Ship Mode",
                    options=SHIP_MODE_OPTIONS,
                    key="ship_mode",
                    on_change=clear_prediction_state,
                )
            with ship_col2:
                order_priority_val = st.selectbox(
                    "Order Priority",
                    options=ORDER_PRIORITY_OPTIONS,
                    key="order_priority",
                    on_change=clear_prediction_state,
                )

            current_order_inputs = build_order_inputs(
                sales_val=sales_val,
                quantity_val=quantity_val,
                discount_val=discount_val,
                order_year_val=order_year_val,
                order_month_val=order_month_val,
                order_quarter_val=order_quarter_val,
                category_val=category_val,
                sub_category_val=sub_category_val,
                segment_val=segment_val,
                country_val=country_val,
                market_val=market_val,
                region_val=region_val,
                ship_mode_val=ship_mode_val,
                order_priority_val=order_priority_val,
            )

            st.write("")
            btn_col1, btn_col2 = st.columns([2, 1])
            with btn_col1:
                predict_clicked = st.button(
                    "PREDICT PROFITABILITY",
                    type="primary",
                    use_container_width=True,
                )
            with btn_col2:
                st.button(
                    "Reset Form",
                    type="secondary",
                    use_container_width=True,
                    on_click=reset_form_inputs,
                )

            if predict_clicked:
                if artifact_load_error is not None:
                    clear_prediction_state()
                    st.session_state["prediction_error"] = (
                        "Unable to load model artifacts: " + artifact_load_error
                    )
                else:
                    try:
                        prediction_result = predict_order_line(
                            order_inputs=current_order_inputs,
                            model=loaded_model,
                            training_feature_columns=loaded_feature_columns,
                            threshold=FROZEN_LOSS_THRESHOLD,
                        )
                        st.session_state["latest_prediction"] = prediction_result
                        st.session_state["predicted_inputs"] = current_order_inputs
                        st.session_state["prediction_error"] = None
                    except ValueError as exc:
                        clear_prediction_state()
                        st.session_state["prediction_error"] = (
                            "Invalid input: " + str(exc)
                        )
                    except Exception:
                        clear_prediction_state()
                        st.session_state["prediction_error"] = (
                            "An unexpected error occurred while running the prediction. "
                            "Please verify your inputs or click Reset Form and try again."
                        )
            else:
                if st.session_state["latest_prediction"] is not None:
                    if st.session_state["predicted_inputs"] != current_order_inputs:
                        clear_prediction_state()

    # ------------------------------------------------------------------
    # SECTION B — PREDICTION RESULT
    # ------------------------------------------------------------------
    with col_result:
        with st.container(border=True):
            st.markdown(
                '<div class="retailscope-section-title">Section B — Prediction Result</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="retailscope-caption">'
                "Live order-line classification output from the Phase 5 XGBoost model."
                "</div>",
                unsafe_allow_html=True,
            )

            if artifact_load_error is not None:
                st.error("Model Artifact Error: " + artifact_load_error)
            elif st.session_state["prediction_error"] is not None:
                st.error(st.session_state["prediction_error"])
            elif st.session_state["latest_prediction"] is not None:
                render_prediction_result(st.session_state["latest_prediction"])
                predicted_inputs = st.session_state["predicted_inputs"]
                if predicted_inputs is not None:
                    predicted_year = predicted_inputs["Order Year"]
                    if predicted_year < 2011 or predicted_year > 2014:
                        st.warning(
                            "Out-of-Domain Year Notice: This prediction uses Order Year "
                            + str(int(predicted_year))
                            + ", which falls outside the 2011–2014 historical dataset "
                            "(2011–2012 training, 2013 validation, 2014 test) and has not been independently validated."
                        )
            else:
                st.markdown(
                    """
                    <div class="result-slot">
                        <div class="result-slot-label">Predicted Class</div>
                        <div class="result-slot-value">Click PREDICT PROFITABILITY to run model</div>
                    </div>
                    <div class="result-slot">
                        <div class="result-slot-label">Model-Estimated Loss Score</div>
                        <div class="result-slot-value">Not calculated yet</div>
                    </div>
                    <div class="result-slot">
                        <div class="result-slot-label">Applied Decision Threshold</div>
                        <div class="result-slot-value">0.80</div>
                    </div>
                    <div class="result-slot">
                        <div class="result-slot-label">Short Interpretation</div>
                        <div class="result-slot-value" style="font-weight: 500; font-size: 0.94rem;">
                            Enter order details on the left and click PREDICT PROFITABILITY to obtain
                            an actual XGBoost classification (0 = Loss-making, 1 = Profitable).
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.caption(
                "Target encoding: 0 = Loss-making, 1 = Profitable | "
                "Frozen loss threshold = " + format(FROZEN_LOSS_THRESHOLD, ".2f")
                + " | Historical data: 2011–2014."
            )


if __name__ == "__main__":
    main()
