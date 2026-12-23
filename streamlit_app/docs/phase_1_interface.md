# RetailScope Streamlit Application — Phase 1: Application Structure & Interface

**Application Directory:** `D:\RetailScope\streamlit_app\`  
**Entry Point:** `streamlit_app/app.py`  
**Phase Scope:** Structure, RetailScope Premium Corporate Light theme, 14-feature order information form, and reserved prediction result area (no live model inference or fabricated predictions).

---

## 1. Folder Structure

```text
D:\RetailScope\streamlit_app\
├── .streamlit\
│   └── config.toml          # Streamlit light theme matching Power BI palette
├── docs\
│   ├── phase_0_audit.md     # Phase 0 model and preprocessing audit
│   └── phase_1_interface.md # Phase 1 UI and structure documentation
├── app.py                   # Streamlit entry point (wide layout, header, Section A & B)
├── config.py                # Verified constants, color palette, 14 features, valid options
└── styles.py                # Custom CSS and RetailScope Royal Blue header renderer
```

---

## 2. Design System Alignment (Power BI Palette)

The interface implements the exact RetailScope Power BI color palette:
- **Page Background:** `#F7F5EF` (warm off-white)
- **Card Background:** `#FFFFFF` (white bordered cards with rounded corners)
- **Header & Primary Action Button (`PREDICT PROFITABILITY`):** `#2949C7` (Primary Royal Blue)
- **Headings & Input Labels:** `#192A56` (Midnight Navy)
- **Secondary Accents:** `#805AD5` (Secondary Violet badge & section group labels) and `#E7A928` (Accent Gold header border)
- **Reserved Result Semantic Colors (ready for Phase 2):** `#16866A` (Profitable Green) and `#D95757` (Loss-making Red)

The branded header displays:
- `RetailScope`
- `GLOBAL RETAIL INTELLIGENCE & ANALYTICS`
- `PREDICTIVE ANALYTICS`

---

## 3. Interface Sections Implemented

### Section A — Order Information (14 Approved Input Features)
Organized into three clear groups:
1. **Transaction & Calendar Details:** `Sales`, `Quantity`, `Discount`, `Order Year`, `Order Month`, `Order Quarter`.
2. **Product & Customer Segment:** `Category`, `Sub-Category` (filtered dynamically by selected `Category`), `Segment`.
3. **Geography & Order Fulfillment:** `Market`, `Region`, `Country`, `Ship Mode`, `Order Priority`.

Includes both a primary **`PREDICT PROFITABILITY`** button and a **`Reset Form`** button.

### Section B — Prediction Result (Reserved Output Area)
Displays clean, non-fabricated reserved slots for:
- **Predicted Class** (`Awaiting Phase 2 Model Integration`)
- **Model-Estimated Score (Loss-Making)** (`Not calculated yet (Phase 1 UI only)`)
- **Applied Decision Threshold** (`0.80 (Frozen from Phase 5 Validation)`)
- **Short Interpretation**

No dummy probabilities or fake predictions are generated in Phase 1.

---

## 4. Phase 1 Coding Style Compliance

All Python files (`app.py`, `config.py`, `styles.py`) use simple variables, basic `if/else` checks, straightforward functions, and clear English comments, avoiding `lambda`, comprehensions, decorators, and complex classes.
