# India Data Analysis Dashboard (`India_Geospatial_Data_Explorer`)

An interactive geospatial data visualization web application built with **Streamlit**, **Pandas**, and **Plotly Express**. This dashboard allows users to explore district-level indicators across India or drill down into specific states on an interactive map.

---

## Features

- **State-Level & National Views:** Explore data across **Overall India** or filter by any individual **State**.
- **Dual-Parameter Mapping:**
  - **Primary Parameter (Size):** Controls the bubble size for each district.
  - **Secondary Parameter (Color):** Controls the continuous color scale (`rainbow`) for each district.
- **Interactive Hover Insights:** Hover over any district marker to view its name and underlying metrics on a clean `carto-positron` base map.

---

## Project Structure

```text
India_Geospatial_Data_Explorer/
├── app.py          # Main Streamlit application script
├── india.csv       # Dataset containing State, District, Latitude, Longitude, and numerical indicators
└── README.md       # Project documentation
```

---

## Prerequisites & Setup

### 1. Create and Activate a Virtual Environment

**Windows (PowerShell / CMD):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Required Dependencies

```bash
pip install pandas numpy streamlit plotly
```

---

## How to Run

Make sure `india.csv` is in the same directory as `app.py`, then launch the app using `streamlit run`:

```bash
streamlit run app.py
```

Once started, open the local URL shown in the terminal (typically `http://localhost:8501`) in your web browser.

---

## Usage Guide

1. Open the sidebar titled **"India's Data analysis"**.
2. Choose **Overall India** or a specific **State** from the **Select a State** dropdown.
3. Choose the **Primary Parameter (Color)** and **Secondary Parameter (Size)** from the available dataset metrics.
4. Click **Plot Graph** to render the interactive district-level scatter map.
