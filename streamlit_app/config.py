"""
Configuration constants for the RetailScope Streamlit application.
All colors, model paths, feature names, and category options are verified
from Phase 0 audit and Phase 5 model artifacts.
"""

from pathlib import Path

# Project paths
APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent
MODEL_PATH = PROJECT_ROOT / "models" / "xgboost_loss_prediction.json"
FEATURE_COLUMNS_PATH = PROJECT_ROOT / "models" / "xgboost_feature_columns.txt"

# Frozen Phase 5 decision threshold for loss-making score (1 - P(Profitable))
FROZEN_LOSS_THRESHOLD = 0.80

# Exact RetailScope Power BI color palette
PALETTE = {
    "primary_blue": "#2949C7",
    "secondary_violet": "#805AD5",
    "accent_gold": "#E7A928",
    "success_green": "#16866A",
    "warning_red": "#D95757",
    "midnight_navy": "#192A56",
    "page_bg": "#F7F5EF",
    "card_bg": "#FFFFFF",
    "border_light": "#E2DED5",
    "muted_text": "#52607A",
}

# Approved 14 raw model input features (matching Phase 5 exact order)
NUMERICAL_FEATURES = [
    "Sales",
    "Quantity",
    "Discount",
    "Order Year",
    "Order Month",
    "Order Quarter",
]

CATEGORICAL_FEATURES = [
    "Category",
    "Sub-Category",
    "Segment",
    "Country",
    "Market",
    "Region",
    "Ship Mode",
    "Order Priority",
]

# Verified categorical options from Global_Superstore_Cleaned.csv
CATEGORY_OPTIONS = [
    "Furniture",
    "Office Supplies",
    "Technology",
]

CATEGORY_SUBCATEGORY_MAP = {
    "Furniture": ["Bookcases", "Chairs", "Furnishings", "Tables"],
    "Office Supplies": [
        "Appliances",
        "Art",
        "Binders",
        "Envelopes",
        "Fasteners",
        "Labels",
        "Paper",
        "Storage",
        "Supplies",
    ],
    "Technology": ["Accessories", "Copiers", "Machines", "Phones"],
}

SEGMENT_OPTIONS = ["Consumer", "Corporate", "Home Office"]

MARKET_OPTIONS = ["APAC", "Africa", "Canada", "EMEA", "EU", "LATAM", "US"]

REGION_OPTIONS = [
    "Africa",
    "Canada",
    "Caribbean",
    "Central",
    "Central Asia",
    "EMEA",
    "East",
    "North",
    "North Asia",
    "Oceania",
    "South",
    "Southeast Asia",
    "West",
]

SHIP_MODE_OPTIONS = [
    "First Class",
    "Same Day",
    "Second Class",
    "Standard Class",
]

ORDER_PRIORITY_OPTIONS = ["Critical", "High", "Low", "Medium"]

COUNTRY_OPTIONS = [
    "Afghanistan", "Albania", "Algeria", "Angola", "Argentina", "Armenia",
    "Australia", "Austria", "Azerbaijan", "Bahrain", "Bangladesh", "Barbados",
    "Belarus", "Belgium", "Benin", "Bolivia", "Bosnia and Herzegovina",
    "Brazil", "Bulgaria", "Burundi", "Cambodia", "Cameroon", "Canada",
    "Central African Republic", "Chad", "Chile", "China", "Colombia",
    "Cote d'Ivoire", "Croatia", "Cuba", "Czech Republic",
    "Democratic Republic of the Congo", "Denmark", "Djibouti",
    "Dominican Republic", "Ecuador", "Egypt", "El Salvador",
    "Equatorial Guinea", "Eritrea", "Estonia", "Ethiopia", "Finland",
    "France", "Gabon", "Georgia", "Germany", "Ghana", "Guadeloupe",
    "Guatemala", "Guinea", "Guinea-Bissau", "Haiti", "Honduras",
    "Hong Kong", "Hungary", "India", "Indonesia", "Iran", "Iraq",
    "Ireland", "Israel", "Italy", "Jamaica", "Japan", "Jordan",
    "Kazakhstan", "Kenya", "Kyrgyzstan", "Lebanon", "Lesotho", "Liberia",
    "Libya", "Lithuania", "Macedonia", "Madagascar", "Malaysia", "Mali",
    "Martinique", "Mauritania", "Mexico", "Moldova", "Mongolia",
    "Montenegro", "Morocco", "Mozambique", "Myanmar (Burma)", "Namibia",
    "Nepal", "Netherlands", "New Zealand", "Nicaragua", "Niger", "Nigeria",
    "Norway", "Pakistan", "Panama", "Papua New Guinea", "Paraguay", "Peru",
    "Philippines", "Poland", "Portugal", "Qatar", "Republic of the Congo",
    "Romania", "Russia", "Rwanda", "Saudi Arabia", "Senegal",
    "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Somalia",
    "South Africa", "South Korea", "South Sudan", "Spain", "Sri Lanka",
    "Sudan", "Swaziland", "Sweden", "Switzerland", "Syria", "Taiwan",
    "Tajikistan", "Tanzania", "Thailand", "Togo", "Trinidad and Tobago",
    "Tunisia", "Turkey", "Turkmenistan", "Uganda", "Ukraine",
    "United Arab Emirates", "United Kingdom", "United States", "Uruguay",
    "Uzbekistan", "Venezuela", "Vietnam", "Yemen", "Zambia", "Zimbabwe",
]

# Default order-line values for clean form initialization and reset
DEFAULT_INPUTS = {
    "sales": 250.00,
    "quantity": 3,
    "discount": 0.00,
    "order_year": 2014,
    "order_month": 6,
    "order_quarter": 2,
    "category": "Technology",
    "sub_category": "Phones",
    "segment": "Consumer",
    "country": "United States",
    "market": "US",
    "region": "West",
    "ship_mode": "Standard Class",
    "order_priority": "Medium",
}
