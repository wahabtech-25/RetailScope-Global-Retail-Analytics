"""
Custom styling helpers for the RetailScope Streamlit application.
Matches the RetailScope Power BI Premium Corporate Light theme.
"""

import streamlit as st
from config import PALETTE


def apply_retailscope_theme():
    """Inject clean CSS matching the RetailScope Power BI color palette."""
    css_code = f"""
    <style>
        /* Page background and base text color */
        .stApp {{
            background-color: {PALETTE["page_bg"]};
            color: {PALETTE["midnight_navy"]};
        }}

        /* Remove default top padding slightly for a clean dashboard layout */
        .block-container {{
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1280px;
        }}

        /* Royal Blue corporate header */
        .retailscope-header {{
            background-color: {PALETTE["primary_blue"]};
            color: #FFFFFF;
            padding: 1.4rem 1.8rem;
            border-radius: 10px;
            border-bottom: 4px solid {PALETTE["accent_gold"]};
            margin-bottom: 1.4rem;
        }}
        .retailscope-brand {{
            font-size: 1.85rem;
            font-weight: 700;
            letter-spacing: 0.4px;
            margin: 0;
            color: #FFFFFF;
        }}
        .retailscope-subtitle {{
            font-size: 0.85rem;
            font-weight: 600;
            letter-spacing: 1.5px;
            margin-top: 0.25rem;
            color: #E8ECF8;
        }}
        .retailscope-badge {{
            display: inline-block;
            margin-top: 0.65rem;
            padding: 0.25rem 0.7rem;
            background-color: {PALETTE["secondary_violet"]};
            color: #FFFFFF;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 1.2px;
            border-radius: 4px;
        }}

        /* White card container styling */
        .retailscope-card {{
            background-color: {PALETTE["card_bg"]};
            border: 1px solid {PALETTE["border_light"]};
            border-radius: 10px;
            padding: 1.25rem 1.4rem;
            margin-bottom: 1rem;
        }}
        .retailscope-section-title {{
            color: {PALETTE["midnight_navy"]};
            font-size: 1.15rem;
            font-weight: 700;
            margin-top: 0;
            margin-bottom: 0.35rem;
            border-left: 4px solid {PALETTE["primary_blue"]};
            padding-left: 0.65rem;
        }}
        .retailscope-group-label {{
            color: {PALETTE["secondary_violet"]};
            font-size: 0.82rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.9px;
            margin-top: 0.6rem;
            margin-bottom: 0.4rem;
        }}
        .retailscope-caption {{
            color: {PALETTE["muted_text"]};
            font-size: 0.88rem;
            margin-bottom: 0.9rem;
        }}

        /* Reserved prediction output slots */
        .result-slot {{
            background-color: {PALETTE["page_bg"]};
            border: 1px solid {PALETTE["border_light"]};
            border-radius: 8px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.75rem;
        }}
        .result-slot-label {{
            color: {PALETTE["muted_text"]};
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            margin-bottom: 0.2rem;
        }}
        .result-slot-value {{
            color: {PALETTE["midnight_navy"]};
            font-size: 1.05rem;
            font-weight: 700;
        }}

        /* Profitable (Green) and Loss-making (Red) prediction banners */
        .prediction-banner-profitable {{
            background-color: #EBF7F3;
            border: 2px solid {PALETTE["success_green"]};
            border-left: 6px solid {PALETTE["success_green"]};
            border-radius: 8px;
            padding: 1rem 1.15rem;
            margin-bottom: 0.9rem;
        }}
        .prediction-banner-loss {{
            background-color: #FDF0F0;
            border: 2px solid {PALETTE["warning_red"]};
            border-left: 6px solid {PALETTE["warning_red"]};
            border-radius: 8px;
            padding: 1rem 1.15rem;
            margin-bottom: 0.9rem;
        }}
        .prediction-banner-title-profitable {{
            color: {PALETTE["success_green"]};
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: 0.4px;
            margin: 0;
        }}
        .prediction-banner-title-loss {{
            color: {PALETTE["warning_red"]};
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: 0.4px;
            margin: 0;
        }}
        .prediction-banner-sub {{
            color: {PALETTE["midnight_navy"]};
            font-size: 0.92rem;
            font-weight: 600;
            margin-top: 0.25rem;
        }}

        /* Primary Predict button styling (Royal Blue) */
        div.stButton > button[kind="primary"] {{
            background-color: {PALETTE["primary_blue"]};
            border: 1px solid {PALETTE["primary_blue"]};
            color: #FFFFFF;
            font-weight: 700;
            letter-spacing: 0.6px;
            border-radius: 6px;
            padding: 0.55rem 1rem;
        }}
        div.stButton > button[kind="primary"]:hover {{
            background-color: {PALETTE["midnight_navy"]};
            border-color: {PALETTE["midnight_navy"]};
        }}

        /* Secondary Reset button styling */
        div.stButton > button[kind="secondary"] {{
            background-color: #FFFFFF;
            border: 1px solid {PALETTE["border_light"]};
            color: {PALETTE["midnight_navy"]};
            font-weight: 600;
            border-radius: 6px;
            padding: 0.55rem 1rem;
        }}

        /* Input labels in Midnight Navy */
        label, .stSelectbox label, .stNumberInput label {{
            color: {PALETTE["midnight_navy"]} !important;
            font-weight: 600 !important;
        }}
    </style>
    """
    st.markdown(css_code, unsafe_allow_html=True)


def render_header():
    """Render the branded Royal Blue RetailScope application header."""
    header_html = """
    <div class="retailscope-header">
        <div class="retailscope-brand">RetailScope</div>
        <div class="retailscope-subtitle">GLOBAL RETAIL INTELLIGENCE &amp; ANALYTICS</div>
        <div class="retailscope-badge">PREDICTIVE ANALYTICS</div>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)
