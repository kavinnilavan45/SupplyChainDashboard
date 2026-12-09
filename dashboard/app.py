from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Supply Chain Logistics Dashboard",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 1A. PROFESSIONAL ENTERPRISE DASHBOARD THEME
# =========================================================

# =========================================================
# 1A. AMETHYST ENTERPRISE DESIGN SYSTEM
# =========================================================

st.markdown(
    """
    <style>
    :root {
        --canvas: #F1F5F9;
        --surface: #FFFFFF;
        --surface-preview: #F8FAFC;
        --border: #CBD5E1;
        --grid: #E2E8F0;
        --selected: #EFF6FF;
        --blue: #2563EB;
        --blue-dark: #1D4ED8;
        --teal: #0D9488;
        --orange: #EA580C;
        --text-primary: #0F172A;
        --text-body: #1E293B;
        --text-label: #475569;
        --text-muted: #64748B;
        --green: #15803D;
        --green-bg: #DCFCE7;
        --blue-badge: #1D4ED8;
        --blue-badge-bg: #DBEAFE;
        --amber: #B45309;
        --amber-bg: #FEF3C7;
        --red: #B91C1C;
        --red-bg: #FEE2E2;
        --shadow: 0 2px 8px rgba(15, 23, 42, 0.05), 0 10px 24px rgba(15, 23, 42, 0.04);
    }

    html, body, [data-testid="stAppViewContainer"], .stApp {
        background: #F1F5F9 !important;
        color: #1E293B !important;
        font-family: "Segoe UI", "Inter", sans-serif;
    }
    [data-testid="stHeader"] {
        background: rgba(241, 245, 249, 0.96) !important;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 1600px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4, h5, h6,
    [data-testid="stMarkdownContainer"] h1,
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3 {
        color: #0F172A !important;
        letter-spacing: -0.025em;
        font-weight: 700 !important;
    }
    h1 { font-size: 1.85rem !important; }
    h2 { font-size: 1.4rem !important; }
    h3 { font-size: 1.1rem !important; }
    p, li, label, [data-testid="stMarkdownContainer"] p {
        color: #1E293B;
    }
    [data-testid="stCaptionContainer"],
    .stCaption,
    small {
        color: #64748B !important;
    }
    [data-testid="stMarkdownContainer"] strong {
        color: #0F172A !important;
    }
    a, a:visited {
        color: #1D4ED8 !important;
    }

    /* Sidebar uses the same clean daytime canvas and white control surfaces. */
    [data-testid="stSidebar"] {
        background: #F8FAFC !important;
        border-right: 1px solid #CBD5E1;
    }
    [data-testid="stSidebar"] > div:first-child {
        background: #F8FAFC !important;
    }
    [data-testid="stSidebar"] * {
        color: #1E293B;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #0F172A !important;
    }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #64748B !important;
    }

    /* Main title container. */
    .enterprise-header {
        position: relative;
        overflow: hidden;
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 16px;
        padding: 26px 30px;
        margin: 0 0 22px 0;
        box-shadow: var(--shadow);
    }
    .enterprise-header::after {
        content: "";
        position: absolute;
        right: -55px;
        top: -95px;
        width: 230px;
        height: 230px;
        border: 1px solid rgba(37, 99, 235, 0.13);
        border-radius: 50%;
        box-shadow: 0 0 0 24px rgba(37, 99, 235, 0.035),
                    0 0 0 50px rgba(37, 99, 235, 0.025);
        pointer-events: none;
    }
    .enterprise-eyebrow {
        color: #2563EB;
        text-transform: uppercase;
        letter-spacing: 1.6px;
        font-size: 0.68rem;
        font-weight: 750;
        margin-bottom: 8px;
    }
    .enterprise-title {
        color: #0F172A;
        font-size: 1.9rem;
        font-weight: 750;
        letter-spacing: -0.7px;
        line-height: 1.2;
        margin-bottom: 8px;
    }
    .enterprise-subtitle {
        color: #475569;
        font-size: 0.93rem;
        margin: 0;
    }
    .build-stamp {
        display: inline-block;
        margin-top: 14px;
        padding: 6px 10px;
        border: 1px solid #BFDBFE;
        border-radius: 7px;
        background: #EFF6FF;
        color: #1D4ED8;
        font-size: 0.66rem;
        font-weight: 750;
        letter-spacing: 1px;
    }

    /* KPI cards. */
    [data-testid="stMetric"] {
        position: relative;
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 13px;
        padding: 16px 18px 14px 19px;
        min-height: 112px;
        box-shadow: var(--shadow);
        transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
    }
    [data-testid="stMetric"]::before {
        content: "";
        position: absolute;
        left: 0;
        top: 13px;
        bottom: 13px;
        width: 3px;
        border-radius: 0 3px 3px 0;
        background: #2563EB;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: #93C5FD;
        box-shadow: 0 5px 12px rgba(15, 23, 42, 0.08);
    }
    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-size: 0.78rem !important;
        font-weight: 650 !important;
    }
    [data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-size: 1.65rem !important;
        font-weight: 750 !important;
    }
    [data-testid="stMetricDelta"] {
        color: #64748B !important;
        font-size: 0.76rem !important;
    }

    /* Make the KPI percentage/delta readable instead of a dark pill. */
    [data-testid="stMetricDelta"],
    [data-testid="stMetricDelta"] *,
    [data-testid="stMetricDelta"] svg {
        color: #475569 !important;
        fill: #475569 !important;
        background: transparent !important;
        -webkit-text-fill-color: #475569 !important;
        opacity: 1 !important;
        font-weight: 650 !important;
    }

    /* Subtle alternating KPI card surfaces and light-to-dark accent rails. */
    [data-testid="stHorizontalBlock"] > div:nth-child(1) [data-testid="stMetric"] {
        background: #FFFFFF !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetric"] {
        background: #F8FAFC !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetric"] {
        background: #EFF6FF !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"] {
        background: #FFFFFF !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(1) [data-testid="stMetric"]::before {
        background: #93C5FD !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetric"]::before {
        background: #2563EB !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetric"]::before {
        background: #0D9488 !important;
    }
    [data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"]::before {
        background: #1E40AF !important;
    }

    /* White chart and data panels. */
    [data-testid="stPlotlyChart"],
    [data-testid="stDataFrame"] {
        position: relative;
        background: #FFFFFF !important;
        border: 1px solid #CBD5E1;
        border-radius: 14px;
        box-shadow: var(--shadow);
        overflow: hidden;
        transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
    }
    [data-testid="stPlotlyChart"] {
        padding: 12px 12px 7px 12px;
    }
    [data-testid="stDataFrame"] {
        padding: 7px;
    }
    [data-testid="stPlotlyChart"]:hover,
    [data-testid="stDataFrame"]:hover {
        transform: translateY(-2px);
        border-color: #93C5FD;
        box-shadow: 0 6px 15px rgba(15, 23, 42, 0.08);
    }
    [data-testid="stElementContainer"]:has(> [data-testid="stPlotlyChart"]),
    [data-testid="stElementContainer"]:has(> [data-testid="stDataFrame"]) {
        background: transparent;
    }

    /* Form controls. */
    [data-baseweb="select"] > div,
    [data-baseweb="input"] > div,
    [data-baseweb="datepicker"] > div,
    [data-testid="stDateInput"] input,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stMultiSelect"] [data-baseweb="select"] > div {
        background: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
    }
    [data-baseweb="select"] input,
    [data-baseweb="input"] input,
    [data-testid="stDateInput"] input {
        color: #1E293B !important;
        -webkit-text-fill-color: #1E293B !important;
    }
    [data-baseweb="select"] svg,
    [data-baseweb="input"] svg {
        fill: #475569 !important;
    }
    [data-baseweb="tag"] {
        background: #DBEAFE !important;
        border: 1px solid #BFDBFE !important;
        color: #1D4ED8 !important;
        border-radius: 6px !important;
    }
    [data-baseweb="tag"] span {
        color: #1D4ED8 !important;
    }
    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {
        background: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        color: #1E293B !important;
    }
    [role="option"] {
        background: #FFFFFF !important;
        color: #1E293B !important;
    }
    [role="option"]:hover,
    [aria-selected="true"] {
        background: #EFF6FF !important;
    }

    /* Buttons and active controls. */
    .stButton > button,
    [data-testid="stDownloadButton"] button,
    [data-testid="stFormSubmitButton"] button {
        background: #2563EB;
        color: #FFFFFF !important;
        border: 1px solid #1D4ED8;
        border-radius: 8px;
        padding: 0.6rem 0.95rem;
        font-weight: 650;
        box-shadow: 0 2px 5px rgba(37, 99, 235, 0.16);
        transition: transform 150ms ease, box-shadow 150ms ease, background 150ms ease;
    }
    .stButton > button:hover,
    [data-testid="stDownloadButton"] button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        background: #1D4ED8;
        border-color: #1D4ED8;
        color: #FFFFFF !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 10px rgba(37, 99, 235, 0.22);
    }
    .stButton > button:focus,
    [data-testid="stDownloadButton"] button:focus {
        outline: 2px solid #93C5FD;
        outline-offset: 2px;
    }

    /* Tabs, expanders, checkboxes, radios and sliders. */
    [data-baseweb="tab-list"] {
        background: #F8FAFC;
        border-bottom: 1px solid #CBD5E1;
        gap: 5px;
    }
    [data-baseweb="tab"] {
        color: #475569 !important;
    }
    [aria-selected="true"][data-baseweb="tab"] {
        color: #1D4ED8 !important;
        border-bottom-color: #2563EB !important;
    }
    [data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
    }
    [data-testid="stExpander"] summary,
    [data-testid="stCheckbox"] label,
    [data-testid="stRadio"] label {
        color: #1E293B !important;
    }
    [data-testid="stSlider"] [role="slider"] {
        background: #2563EB;
        border-color: #2563EB;
    }

    /* Alerts and separators. */
    hr {
        border: none;
        border-top: 1px solid #CBD5E1;
        margin: 1.55rem 0;
    }
    [data-testid="stAlert"] {
        background: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-radius: 10px;
        color: #1E293B;
    }
    .section-note {
        color: #64748B;
        font-size: 0.82rem;
        margin-top: -8px;
        margin-bottom: 12px;
    }

    /* HTML tables: consistent, directly controlled colours. */
    .amethyst-table-scroll {
        width: 100%;
        overflow: auto;
        border: 1px solid #CBD5E1;
        border-radius: 12px;
        background: #F8FAFC;
        box-shadow: var(--shadow);
        scrollbar-color: #94A3B8 #F1F5F9;
    }
    .amethyst-html-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        color: #1E293B !important;
        background: #F8FAFC !important;
        font-family: "Segoe UI", "Inter", sans-serif;
        font-size: 0.84rem;
        line-height: 1.45;
    }
    .amethyst-html-table thead th {
        position: sticky;
        top: 0;
        z-index: 2;
        padding: 12px 14px;
        text-align: left;
        white-space: nowrap;
        color: #475569 !important;
        background: #F1F5F9 !important;
        border-bottom: 1px solid #CBD5E1;
        font-weight: 700;
    }
    .amethyst-html-table tbody td {
        padding: 11px 14px;
        color: #1E293B !important;
        background: #F8FAFC !important;
        border-bottom: 1px solid #E2E8F0;
        white-space: nowrap;
    }
    .amethyst-html-table tbody tr:nth-child(even) td {
        background: #FFFFFF !important;
    }
    .amethyst-html-table tbody tr:hover td {
        background: #EFF6FF !important;
        color: #1E293B !important;
    }
    .amethyst-html-table tbody tr:hover td:first-child {
        border-left: 2px solid #2563EB;
        padding-left: 12px;
    }
    .status-pill {
        display: inline-block;
        padding: 3px 9px;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        line-height: 1.5;
        white-space: nowrap;
    }
    .status-cleared { color: #15803D !important; background: #DCFCE7 !important; }
    .status-transit { color: #1D4ED8 !important; background: #DBEAFE !important; }
    .status-delayed { color: #B45309 !important; background: #FEF3C7 !important; }
    .status-critical { color: #B91C1C !important; background: #FEE2E2 !important; }
    .container-id { color: #1D4ED8 !important; font-weight: 650; }

    @media (prefers-reduced-motion: reduce) {
        [data-testid="stMetric"],
        [data-testid="stPlotlyChart"],
        [data-testid="stDataFrame"],
        .stButton > button,
        [data-testid="stDownloadButton"] button {
            transition: none;
        }
        [data-testid="stMetric"]:hover,
        [data-testid="stPlotlyChart"]:hover,
        [data-testid="stDataFrame"]:hover,
        .stButton > button:hover,
        [data-testid="stDownloadButton"] button:hover {
            transform: none;
        }
    }
    

    /* Sidebar reopen control: keep the toggle visible when the sidebar is collapsed. */
    [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        z-index: 1000000 !important;
    }

    [data-testid="collapsedControl"] button,
    [data-testid="stSidebarCollapsedControl"] button {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        background: #FFFFFF !important;
        color: #1D4ED8 !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.12) !important;
        min-width: 2.25rem !important;
        min-height: 2.25rem !important;
    }

    [data-testid="collapsedControl"] button svg,
    [data-testid="stSidebarCollapsedControl"] button svg {
        color: #1D4ED8 !important;
        fill: #1D4ED8 !important;
        stroke: #1D4ED8 !important;
        opacity: 1 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Reusable Plotly template using the daytime logistics palette.
pio.templates["logistics_day"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Segoe UI, Inter, sans-serif",
            color="#1E293B",
            size=12
        ),
        title=dict(
            font=dict(color="#0F172A", size=16),
            x=0.02,
            xanchor="left"
        ),
        xaxis=dict(
            color="#475569",
            gridcolor="#E2E8F0",
            linecolor="#CBD5E1",
            zerolinecolor="#CBD5E1",
            tickfont=dict(color="#64748B"),
            title=dict(font=dict(color="#475569"))
        ),
        yaxis=dict(
            color="#475569",
            gridcolor="#E2E8F0",
            linecolor="#CBD5E1",
            zerolinecolor="#CBD5E1",
            tickfont=dict(color="#64748B"),
            title=dict(font=dict(color="#475569"))
        ),
        geo=dict(
            bgcolor="#FFFFFF",
            showocean=True,
            oceancolor="#DCE6F2",
            showland=True,
            landcolor="#E5E7EB",
            showcountries=True,
            countrycolor="#FFFFFF",
            showcoastlines=True,
            coastlinecolor="#CBD5E1"
        ),
        legend=dict(
            bgcolor="rgba(255,255,255,0.92)",
            bordercolor="#E2E8F0",
            borderwidth=1,
            font=dict(color="#475569")
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(color="#1E293B")
        ),
        colorway=["#2563EB", "#0D9488", "#EA580C", "#64748B", "#16A34A", "#0284C7"]
    )
)
px.defaults.template = "logistics_day"
pio.templates.default = "logistics_day"
px.defaults.color_discrete_sequence = [
    "#2563EB", "#0D9488", "#EA580C", "#64748B", "#16A34A", "#0284C7"
]
px.defaults.color_continuous_scale = [
    "#DBEAFE", "#93C5FD", "#60A5FA", "#2563EB", "#1D4ED8"
]


def amethyst_table(dataframe):
    """Compatibility helper for any remaining Streamlit dataframe grid."""
    return (
        dataframe.style
        .set_properties(**{
            "background-color": "#F8FAFC",
            "color": "#1E293B",
            "border-color": "#E2E8F0",
        })
        .set_table_styles([
            {"selector": "th", "props": [
                ("background-color", "#F1F5F9"),
                ("color", "#475569"),
                ("border-color", "#CBD5E1"),
                ("font-weight", "700"),
            ]},
            {"selector": "td", "props": [
                ("background-color", "#F8FAFC"),
                ("color", "#1E293B"),
                ("border-color", "#E2E8F0"),
            ]},
        ])
    )


def render_amethyst_table(dataframe, max_height=560):
    """Render a light HTML table and style delivery status values as pills."""
    from html import escape

    if dataframe is None or dataframe.empty:
        st.info("No records are available for the current filters.")
        return

    headers = "".join(f"<th>{escape(str(column))}</th>" for column in dataframe.columns)
    body_rows = []
    for _, row in dataframe.iterrows():
        cells = []
        for column in dataframe.columns:
            value = row[column]
            display_value = "—" if pd.isna(value) else str(value)
            safe_value = escape(display_value)

            if column == "Delivery_Status":
                status_key = display_value.strip().lower()
                if status_key in {"on time", "on schedule", "cleared"}:
                    safe_value = f'<span class="status-pill status-cleared">{safe_value}</span>'
                elif status_key in {"in transit", "loading", "at port"}:
                    safe_value = f'<span class="status-pill status-transit">{safe_value}</span>'
                elif status_key in {"delayed", "customs hold"}:
                    safe_value = f'<span class="status-pill status-delayed">{safe_value}</span>'
                elif status_key in {"damaged", "overdue", "critical"}:
                    safe_value = f'<span class="status-pill status-critical">{safe_value}</span>'

            if column in {"Order Id", "Vehicle_ID"}:
                safe_value = f'<span class="container-id">{safe_value}</span>'

            cells.append(f"<td>{safe_value}</td>")
        body_rows.append("<tr>" + "".join(cells) + "</tr>")

    html_table = (
        '<table class="amethyst-html-table"><thead><tr>'
        + headers
        + "</tr></thead><tbody>"
        + "".join(body_rows)
        + "</tbody></table>"
    )
    st.markdown(
        f'<div class="amethyst-table-scroll" style="max-height:{int(max_height)}px;">'
        f'{html_table}</div>',
        unsafe_allow_html=True
    )


# =========================================================
# 2. PROJECT PATHS
# =========================================================

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_CANDIDATES = [SCRIPT_DIR, SCRIPT_DIR.parent]
PROJECT_DIR = next(
    (candidate for candidate in PROJECT_CANDIDATES
     if (candidate / "data" / "processed" / "orders_prepared.csv").exists()),
    SCRIPT_DIR.parent
)

PREPARED_DATA_PATH = PROJECT_DIR / "data" / "processed" / "orders_prepared.csv"
RAW_DATA_PATH = PROJECT_DIR / "data" / "raw" / "DataCoSupplyChainDataset.csv"


# =========================================================
# 3. LOAD PREPARED DATA
# =========================================================

@st.cache_data
def load_prepared_data():

    data = pd.read_csv(PREPARED_DATA_PATH)

    data["Order_Date"] = pd.to_datetime(
        data["Order_Date"],
        errors="coerce"
    )

    data["Actual_Delay"] = pd.to_numeric(
        data["Actual_Delay"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["Order_Date", "Actual_Delay"]
    ).copy()

    data["Actual_Delay"] = data["Actual_Delay"].astype(int)

    return data


# =========================================================
# 4. LOAD RAW DATA FOR DELIVERY TIME ANALYSIS
# =========================================================

@st.cache_data
def load_raw_data():

    raw = pd.read_csv(
        RAW_DATA_PATH,
        encoding="latin1",
        usecols=[
            "Order Id",
            "Days for shipping (real)",
            "Days for shipment (scheduled)"
        ]
    )

    # One row per order
    shipment_time = (
        raw.groupby("Order Id")
        .agg(
            Actual_Days=(
                "Days for shipping (real)", "first"
            ),
            Scheduled_Days_Raw=(
                "Days for shipment (scheduled)", "first"
            )
        )
        .reset_index()
    )

    shipment_time["Delay_Duration"] = (
        shipment_time["Actual_Days"]
        - shipment_time["Scheduled_Days_Raw"]
    ).clip(lower=0)

    return shipment_time


# =========================================================
# 5. LOAD BOTH DATASETS
# =========================================================

try:

    df = load_prepared_data()

except FileNotFoundError:

    st.error(
        "Prepared dataset not found at the expected location:"
        f" {PREPARED_DATA_PATH}"
    )

    st.stop()


try:

    delivery_time_data = load_raw_data()

    df = df.merge(
        delivery_time_data,
        on="Order Id",
        how="left"
    )

except FileNotFoundError:

    st.error(
        "Original dataset not found at the expected location:"
        f" {RAW_DATA_PATH}"
    )

    st.stop()


# =========================================================
# 6. DASHBOARD HEADER
# =========================================================

st.markdown(
    """
    <div class="enterprise-header">
        <div class="enterprise-eyebrow">Operations intelligence</div>
        <div class="enterprise-title">Supply Chain Logistics Dashboard</div>
        <p class="enterprise-subtitle">
            Shipment performance, delivery reliability, geographical coverage and fleet analytics
        </p>
        
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# =========================================================
# 7. SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("## CONTROL PANEL")


st.sidebar.markdown("### Shipment Filters")
st.sidebar.caption("Adjust the filters to update all dashboard metrics and charts.")

minimum_date = df["Order_Date"].min().date()
maximum_date = df["Order_Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select shipment date range",
    value=(minimum_date, maximum_date),
    min_value=minimum_date,
    max_value=maximum_date
)

if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates
    else:
        start_date = selected_dates[0]
        end_date = selected_dates[0]

else:
    start_date = selected_dates
    end_date = selected_dates


markets = sorted(
    df["Market"].dropna().unique().tolist()
)

selected_markets = st.sidebar.multiselect(
    "Select market",
    options=markets,
    default=markets
)


shipping_modes = sorted(
    df["Shipping_Mode"].dropna().unique().tolist()
)

selected_shipping_modes = st.sidebar.multiselect(
    "Select shipping mode",
    options=shipping_modes,
    default=shipping_modes
)


# =========================================================
# 8. APPLY FILTERS
# =========================================================

filtered_df = df[
    (df["Order_Date"].dt.date >= start_date)
    &
    (df["Order_Date"].dt.date <= end_date)
    &
    (df["Market"].isin(selected_markets))
    &
    (df["Shipping_Mode"].isin(selected_shipping_modes))
].copy()


# =========================================================
# 8A. SIMULATED VEHICLE ASSIGNMENTS
# =========================================================

# The source dataset has no vehicle records. These IDs and assignments
# are generated for demonstration and must not be treated as real fleet data.
VEHICLE_TYPES = {
    "TRK": "Truck",
    "VAN": "Van",
    "BIK": "Bike",
}

FLEET_SIZE_PER_TYPE = 12
vehicle_records = []

for prefix, vehicle_type in VEHICLE_TYPES.items():
    for number in range(1, FLEET_SIZE_PER_TYPE + 1):
        vehicle_records.append({
            "Vehicle_ID": f"{prefix}-{number:03d}",
            "Vehicle_Type": vehicle_type,
        })

vehicle_fleet = pd.DataFrame(vehicle_records)

# A stable hash keeps each shipment assigned to the same vehicle
# every time the Streamlit app reruns.
vehicle_slots = len(vehicle_fleet)
shipment_hashes = pd.util.hash_pandas_object(
    filtered_df["Order Id"].astype(str),
    index=False
).astype("uint64")

filtered_df["Vehicle_Slot"] = (shipment_hashes % vehicle_slots).astype(int)
vehicle_lookup = vehicle_fleet.reset_index().rename(
    columns={"index": "Vehicle_Slot"}
)

filtered_df = filtered_df.merge(
    vehicle_lookup,
    on="Vehicle_Slot",
    how="left"
)


# =========================================================
# 9. CHECK FILTERED DATA
# =========================================================

st.header(" Shipment Overview")

if filtered_df.empty:

    st.warning(
        "No shipments found for the selected filters. "
        "Please change your filters."
    )

    st.stop()


# =========================================================
# 10. CALCULATE KPI VALUES
# =========================================================

total_shipments = len(filtered_df)

delayed_shipments = int(
    (filtered_df["Actual_Delay"] == 1).sum()
)

on_time_shipments = int(
    (filtered_df["Actual_Delay"] == 0).sum()
)

delay_rate = (
    delayed_shipments / total_shipments
) * 100

on_time_rate = (
    on_time_shipments / total_shipments
) * 100

average_actual_time = filtered_df[
    "Actual_Days"
].mean()

average_scheduled_time = filtered_df[
    "Scheduled_Days_Raw"
].mean()

average_delay_duration = filtered_df.loc[
    filtered_df["Actual_Delay"] == 1,
    "Delay_Duration"
].mean()

countries_covered = filtered_df[
    "Order_Country"
].nunique()


# =========================================================
# 11. DISPLAY EIGHT KPI CARDS
# =========================================================

st.subheader("Key Performance Indicators")

# First row

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Shipments",
        f"{total_shipments:,}"
    )

with col2:

    st.metric(
        "Delayed Shipments",
        f"{delayed_shipments:,}",
        delta=f"{delay_rate:.2f}% delay rate",
        delta_color="off"
    )

with col3:

    st.metric(
        "On-time Shipments",
        f"{on_time_shipments:,}"
    )

with col4:

    st.metric(
        "On-time Delivery Rate",
        f"{on_time_rate:.2f}%"
    )


# Second row

col5, col6, col7, col8 = st.columns(4)

with col5:

    st.metric(
        "Average Actual Delivery Time",
        f"{average_actual_time:.2f} days"
    )

with col6:

    st.metric(
        "Average Scheduled Delivery Time",
        f"{average_scheduled_time:.2f} days"
    )

with col7:

    if pd.notna(average_delay_duration):

        st.metric(
            "Average Delay Duration",
            f"{average_delay_duration:.2f} days"
        )

    else:

        st.metric(
            "Average Delay Duration",
            "N/A"
        )

with col8:

    st.metric(
        "Countries Covered",
        f"{countries_covered:,}"
    )


st.divider()


# =========================================================
# 12. GEOGRAPHICAL SHIPMENT COVERAGE MAP
# =========================================================

st.subheader(" Shipment Coverage by Country")

country_summary = (
    filtered_df
    .groupby("Order_Country")
    .agg(
        Total_Shipments=("Actual_Delay", "count"),
        Delayed_Shipments=("Actual_Delay", "sum")
    )
    .reset_index()
)

country_summary["Delay_Rate"] = (
    country_summary["Delayed_Shipments"]
    / country_summary["Total_Shipments"]
) * 100

map_col1, map_col2 = st.columns([3, 1])

with map_col1:

    shipment_map = px.choropleth(
        country_summary,
        locations="Order_Country",
        locationmode="country names",
        color="Total_Shipments",
        hover_name="Order_Country",
        hover_data={
            "Total_Shipments": True,
            "Delayed_Shipments": True,
            "Delay_Rate": ":.2f",
            "Order_Country": False
        },
        color_continuous_scale=["#DBEAFE", "#93C5FD", "#60A5FA", "#2563EB", "#1D4ED8"],
        title="Global Shipment Distribution"
    )

    shipment_map.update_layout(
        height=550,
        margin=dict(l=0, r=0, t=50, b=0),
        paper_bgcolor="#FFFFFF",
        font=dict(color="#1E293B")
    )

    st.plotly_chart(
        shipment_map,
        use_container_width=True,
        theme=None
    )

with map_col2:

    st.markdown("#### Coverage Summary")

    st.metric(
        "Countries",
        countries_covered
    )

    st.metric(
        "Total Shipments",
        f"{total_shipments:,}"
    )

    st.metric(
        "Delayed Shipments",
        f"{delayed_shipments:,}"
    )

    st.caption(
        "Map color represents shipment volume by country."
    )


st.divider()


# =========================================================
# 13. MONTHLY SHIPMENT PERFORMANCE
# =========================================================

st.subheader("Monthly Shipment Performance")

monthly_data = filtered_df.copy()

monthly_data["Shipment_Month"] = (
    monthly_data["Order_Date"]
    .dt.to_period("M")
    .dt.to_timestamp()
)

monthly_summary = (
    monthly_data
    .groupby("Shipment_Month")
    .agg(
        Total_Shipments=("Actual_Delay", "count"),
        Delayed_Shipments=("Actual_Delay", "sum")
    )
    .reset_index()
)

monthly_summary["On_Time_Shipments"] = (
    monthly_summary["Total_Shipments"]
    - monthly_summary["Delayed_Shipments"]
)

monthly_summary["Delay_Rate"] = (
    monthly_summary["Delayed_Shipments"]
    / monthly_summary["Total_Shipments"]
) * 100


chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    monthly_chart = px.line(
        monthly_summary,
        x="Shipment_Month",
        y=[
            "Total_Shipments",
            "Delayed_Shipments"
        ],
        markers=True,
        title="Monthly Shipment Volume",
        labels={
            "Shipment_Month": "Month",
            "value": "Number of Shipments",
            "variable": "Shipment Category"
        }
    )

    monthly_chart.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1E293B"),
        hovermode="x unified",
        colorway=["#2563EB", "#0D9488"],
        xaxis=dict(gridcolor="#E2E8F0"),
        yaxis=dict(gridcolor="#E2E8F0")
    )

    st.plotly_chart(
        monthly_chart,
        use_container_width=True,
        theme=None
    )


with chart_col2:

    monthly_delay_chart = px.line(
        monthly_summary,
        x="Shipment_Month",
        y="Delay_Rate",
        markers=True,
        title="Monthly Shipment Delay Rate",
        labels={
            "Shipment_Month": "Month",
            "Delay_Rate": "Delay Rate (%)"
        }
    )

    monthly_delay_chart.update_traces(
        line=dict(color="#EA580C", width=3),
        marker=dict(color="#EA580C", size=7)
    )
    monthly_delay_chart.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1E293B"),
        yaxis_title="Delay Rate (%)",
        hovermode="x unified",
        xaxis=dict(gridcolor="#E2E8F0"),
        yaxis=dict(gridcolor="#E2E8F0")
    )

    st.plotly_chart(
        monthly_delay_chart,
        use_container_width=True,
        theme=None
    )


st.divider()


# =========================================================
# 14. SHIPPING MODE PERFORMANCE
# =========================================================

st.subheader("Delivery Performance by Shipping Mode")

shipping_summary = (
    filtered_df
    .groupby("Shipping_Mode")
    .agg(
        Total_Shipments=("Actual_Delay", "count"),
        Delayed_Shipments=("Actual_Delay", "sum")
    )
    .reset_index()
)

shipping_summary["Delay_Rate"] = (
    shipping_summary["Delayed_Shipments"]
    / shipping_summary["Total_Shipments"]
) * 100

shipping_chart = px.bar(
    shipping_summary,
    x="Shipping_Mode",
    y="Delay_Rate",
    color="Shipping_Mode",
    color_discrete_map={
        "First Class": "#BFDBFE",
        "Same Day": "#60A5FA",
        "Second Class": "#2563EB",
        "Standard Class": "#1E40AF"
    },
    text="Delay_Rate",
    title="Delay Rate by Shipping Mode",
    labels={
        "Shipping_Mode": "Shipping Mode",
        "Delay_Rate": "Delay Rate (%)"
    }
)

shipping_chart.update_traces(
    textfont=dict(color="#0F172A", size=12),
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

shipping_chart.update_layout(
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#1E293B"),
    showlegend=False,
    yaxis_title="Delay Rate (%)",
    xaxis=dict(gridcolor="#E2E8F0"),
    yaxis=dict(gridcolor="#E2E8F0")
)

st.plotly_chart(
    shipping_chart,
    use_container_width=True,
    theme=None
)


# =========================================================
# 14A. SIMULATED VEHICLE FLEET MANAGEMENT
# =========================================================

st.divider()

st.header("Vehicle Assessment & Fleet Management")


# Aggregate filtered shipments by the simulated vehicle assignment.
vehicle_summary = (
    filtered_df
    .groupby(["Vehicle_ID", "Vehicle_Type"])
    .agg(
        Assigned_Shipments=("Actual_Delay", "count"),
        Delayed_Shipments=("Actual_Delay", "sum")
    )
    .reset_index()
)

# Include vehicles with zero shipments in the currently selected filters.
vehicle_summary = vehicle_fleet.merge(
    vehicle_summary,
    on=["Vehicle_ID", "Vehicle_Type"],
    how="left"
)

vehicle_summary["Assigned_Shipments"] = (
    vehicle_summary["Assigned_Shipments"].fillna(0).astype(int)
)
vehicle_summary["Delayed_Shipments"] = (
    vehicle_summary["Delayed_Shipments"].fillna(0).astype(int)
)
vehicle_summary["Delay_Rate"] = (
    vehicle_summary["Delayed_Shipments"]
    .div(vehicle_summary["Assigned_Shipments"].replace(0, pd.NA))
    .mul(100)
    .fillna(0)
)
vehicle_summary["Assignment_Status"] = vehicle_summary[
    "Assigned_Shipments"
].apply(
    lambda count: "Assigned in selected filters" if count > 0
    else "No shipments in selected filters"
)

total_vehicles = len(vehicle_fleet)
assigned_vehicles = int(
    (vehicle_summary["Assigned_Shipments"] > 0).sum()
)
unassigned_vehicles = total_vehicles - assigned_vehicles
fleet_utilization = (
    assigned_vehicles / total_vehicles * 100
    if total_vehicles else 0
)

fleet_col1, fleet_col2, fleet_col3, fleet_col4 = st.columns(4)

with fleet_col1:
    st.metric("Fleet Size", total_vehicles)

with fleet_col2:
    st.metric("Vehicles Assigned", assigned_vehicles)

with fleet_col3:
    st.metric("Unassigned Vehicles", unassigned_vehicles)

with fleet_col4:
    st.metric("Fleet Utilization (Selected Filters)", f"{fleet_utilization:.1f}%")

vehicle_type_summary = (
    vehicle_summary
    .groupby("Vehicle_Type")
    .agg(
        Total_Vehicles=("Vehicle_ID", "count"),
        Assigned_Vehicles=(
            "Assigned_Shipments",
            lambda values: int((values > 0).sum())
        ),
        Total_Shipments=("Assigned_Shipments", "sum"),
        Delayed_Shipments=("Delayed_Shipments", "sum")
    )
    .reset_index()
)

vehicle_type_summary["Delay_Rate"] = (
    vehicle_type_summary["Delayed_Shipments"]
    .div(vehicle_type_summary["Total_Shipments"].replace(0, pd.NA))
    .mul(100)
    .fillna(0)
)

vehicle_chart_col1, vehicle_chart_col2 = st.columns(2)

with vehicle_chart_col1:
    type_volume_chart = px.bar(
        vehicle_type_summary,
        x="Vehicle_Type",
        y="Total_Shipments",
        color="Vehicle_Type",
        color_discrete_map={
            "Bike": "#93C5FD",
            "Truck": "#2563EB",
            "Van": "#1E40AF"
        },
        text="Total_Shipments",
        title="Shipments by Vehicle Type",
        labels={
            "Vehicle_Type": "Vehicle Type",
            "Total_Shipments": "Assigned Shipments"
        }
    )
    type_volume_chart.update_traces(textfont=dict(color="#0F172A", size=12))
    type_volume_chart.update_layout(paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#1E293B"), showlegend=False, xaxis=dict(gridcolor="#E2E8F0"), yaxis=dict(gridcolor="#E2E8F0"))
    st.plotly_chart(type_volume_chart, use_container_width=True,
        theme=None)

with vehicle_chart_col2:
    type_delay_chart = px.bar(
        vehicle_type_summary,
        x="Vehicle_Type",
        y="Delay_Rate",
        color="Vehicle_Type",
        color_discrete_map={
            "Bike": "#FED7AA",
            "Truck": "#F97316",
            "Van": "#9A3412"
        },
        text="Delay_Rate",
        title="Delay Rate by Vehicle Type",
        labels={
            "Vehicle_Type": "Vehicle Type",
            "Delay_Rate": "Delay Rate (%)"
        }
    )
    type_delay_chart.update_traces(
        textfont=dict(color="#0F172A", size=12),
        texttemplate="%{text:.1f}%",
        textposition="outside"
    )
    type_delay_chart.update_layout(paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#1E293B"), showlegend=False, yaxis_title="Delay Rate (%)", xaxis=dict(gridcolor="#E2E8F0"), yaxis=dict(gridcolor="#E2E8F0"))
    st.plotly_chart(type_delay_chart, use_container_width=True,
        theme=None)

st.subheader("Vehicle Assessment Details")


vehicle_assessment_columns = [
    "Vehicle_ID",
    "Vehicle_Type",
    "Assigned_Shipments",
    "Delayed_Shipments",
    "Delay_Rate",
    "Assignment_Status"
]

vehicle_assessment_display = vehicle_summary[
    vehicle_assessment_columns
].sort_values(
    ["Assigned_Shipments", "Vehicle_ID"],
    ascending=[False, True]
).copy()

vehicle_assessment_display["Delay_Rate"] = (
    vehicle_assessment_display["Delay_Rate"].map(lambda value: f"{value:.1f}%")
)

render_amethyst_table(vehicle_assessment_display, max_height=520)


# =========================================================
# 15. REGIONAL SHIPMENT ANALYSIS
# =========================================================

st.divider()

st.subheader("Delivery Performance by Region")

region_summary = (
    filtered_df
    .groupby("Order_Region")
    .agg(
        Total_Shipments=("Actual_Delay", "count"),
        Delayed_Shipments=("Actual_Delay", "sum")
    )
    .reset_index()
)

region_summary["Delay_Rate"] = (
    region_summary["Delayed_Shipments"]
    / region_summary["Total_Shipments"]
) * 100

region_summary = region_summary.sort_values(
    "Delay_Rate",
    ascending=False
)

region_chart = px.bar(
    region_summary.head(15),
    x="Delay_Rate",
    y="Order_Region",
    orientation="h",
    color="Delay_Rate",
    color_continuous_scale=["#FFEDD5", "#FDBA74", "#FB923C", "#EA580C", "#9A3412"],
    text="Delay_Rate",
    title="Top 15 Regions by Shipment Delay Rate",
    labels={
        "Order_Region": "Region",
        "Delay_Rate": "Delay Rate (%)"
    }
)

region_chart.update_traces(
    textfont=dict(color="#0F172A", size=11),
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

region_chart.update_layout(
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#1E293B"),
    yaxis={"categoryorder": "total ascending", "gridcolor": "#E2E8F0"},
    xaxis=dict(gridcolor="#E2E8F0"),
    xaxis_title="Delay Rate (%)"
)

st.plotly_chart(
    region_chart,
    use_container_width=True,
    theme=None
)


# =========================================================
# 16. SHIPMENT DATA PREVIEW
# =========================================================

st.divider()

st.subheader("Shipment Data Preview")

display_columns = [
    "Order Id",
    "Order_Date",
    "Order_Month",
    "Shipping_Mode",
    "Payment_Type",
    "Customer_Segment",
    "Market",
    "Order_Country",
    "Order_Region",
    "Scheduled_Days",
    "Actual_Days",
    "Delay_Duration",
    "Number_of_Items",
    "Number_of_Products",
    "Number_of_Categories",
    "Total_Quantity",
    "Vehicle_ID",
    "Vehicle_Type",
    "Actual_Delay"
]

available_columns = [
    column
    for column in display_columns
    if column in filtered_df.columns
]

display_df = filtered_df[available_columns].copy()

display_df["Delivery_Status"] = (
    display_df["Actual_Delay"]
    .map({
        0: "On Time",
        1: "Delayed"
    })
)

display_df = display_df.drop(columns=["Actual_Delay"], errors="ignore")


render_amethyst_table(display_df.head(200), max_height=560)


# =========================================================
# 17. DOWNLOAD FILTERED SHIPMENT DATA
# =========================================================

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Shipment Data",
    data=csv_data,
    file_name="filtered_shipment_data.csv",
    mime="text/csv"
)