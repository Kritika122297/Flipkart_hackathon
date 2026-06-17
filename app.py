"""
🅿️ ParkWatch AI — Parking-Induced Congestion Intelligence Dashboard
Flipkart Gridlock Hackathon 2.0 — Round 2
Theme: Parking-Induced Congestion in Bengaluru
Run: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from collections import Counter
import os, json
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PAGE CONFIG
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.set_page_config(
    page_title="ParkWatch AI — Bengaluru",
    page_icon="🅿️",
    layout="wide",
    initial_sidebar_state="collapsed",
)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# CUSTOM CSS — DARK GLASSMORPHISM THEME
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
/* ── Root variables ── */
:root {
    --accent-1: #6C63FF;
    --accent-2: #00D2FF;
    --accent-3: #7C4DFF;
    --bg-dark: #0E1117;
    --card-bg: rgba(30, 33, 48, 0.65);
    --glass-border: rgba(108, 99, 255, 0.15);
    --text-primary: #E8E8E8;
    --text-muted: #888;
}
/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}
.stApp {
    background: linear-gradient(135deg, #0E1117 0%, #1a1a2e 40%, #16213e 100%);
}
/* ── Hide Streamlit defaults ── */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
div[data-testid="stToolbar"] {display: none;}
div[data-testid="stDecoration"] {display: none;}
/* ── Tab styling ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(30, 33, 48, 0.5);
    border-radius: 12px;
    padding: 6px;
    border: 1px solid rgba(108, 99, 255, 0.12);
}
.stTabs [data-baseweb="tab"] {
    height: 46px;
    border-radius: 10px;
    color: #888;
    font-weight: 600;
    font-size: 0.9rem;
    padding: 0 20px;
    background: transparent;
    border: none;
    transition: all 0.3s ease;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(108,99,255,0.25), rgba(0,210,255,0.15)) !important;
    color: #fff !important;
    border: 1px solid rgba(108,99,255,0.3) !important;
    box-shadow: 0 0 15px rgba(108,99,255,0.15);
}
.stTabs [data-baseweb="tab-highlight"] {
    display: none;
}
.stTabs [data-baseweb="tab-border"] {
    display: none;
}
/* ── KPI Cards ── */
.kpi-card {
    background: linear-gradient(135deg, rgba(108,99,255,0.18), rgba(0,210,255,0.10));
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(108,99,255,0.2);
    border-radius: 16px;
    padding: 24px 20px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 3px;
    background: linear-gradient(90deg, #6C63FF, #00D2FF);
}
.kpi-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(108,99,255,0.2);
}
.kpi-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: #888;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    margin-bottom: 6px;
}
.kpi-value {
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #6C63FF, #00D2FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.15;
}
.kpi-sub {
    font-size: 0.78rem;
    color: #666;
    margin-top: 4px;
}
/* ── Section headers ── */
.section-header {
    font-size: 1.6rem;
    font-weight: 700;
    color: #E8E8E8;
    margin-bottom: 4px;
}
.section-sub {
    font-size: 0.92rem;
    color: #666;
    margin-bottom: 20px;
}
/* ── Glass panels ── */
.glass-panel {
    background: rgba(30, 33, 48, 0.55);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(108,99,255,0.12);
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.25);
}
/* ── Impact cards ── */
.impact-card {
    background: linear-gradient(135deg, rgba(255,75,75,0.12), rgba(255,165,0,0.08));
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,75,75,0.2);
    border-radius: 16px;
    padding: 22px 18px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
.impact-card .kpi-value {
    background: linear-gradient(135deg, #FF4B4B, #FFA500);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
/* ── Savings card ── */
.savings-card {
    background: linear-gradient(135deg, rgba(0,210,100,0.12), rgba(0,210,255,0.08));
    backdrop-filter: blur(16px);
    border: 1px solid rgba(0,210,100,0.2);
    border-radius: 16px;
    padding: 22px 18px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
.savings-card .kpi-value {
    background: linear-gradient(135deg, #00D264, #00D2FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(108,99,255,0.3); border-radius: 3px; }
/* ── Expander styling ── */
.streamlit-expanderHeader {
    font-weight: 600;
    color: #bbb !important;
    background: rgba(30, 33, 48, 0.5);
    border-radius: 10px;
}
/* ── Dataframe header ── */
div[data-testid="stDataFrame"] th {
    background: rgba(108,99,255,0.15) !important;
    color: #E8E8E8 !important;
    font-weight: 700 !important;
}
/* ── Plotly chart containers ── */
.stPlotlyChart {
    border-radius: 14px;
    overflow: hidden;
}
</style>
""", unsafe_allow_html=True)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# HEADER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown("""
<div style='text-align:center; padding: 20px 0 10px 0;'>
    <h1 style='background: linear-gradient(90deg, #6C63FF, #00D2FF);
               -webkit-background-clip: text; -webkit-text-fill-color: transparent;
               font-size: 2.8rem; font-weight: 800; margin-bottom: 0;'>
        🅿️ ParkWatch AI
    </h1>
    <p style='color: #888; font-size: 1.1rem; margin-top: 5px;'>
        AI-Powered Parking Intelligence for Bengaluru Traffic Police
    </p>
    <p style='color: #555; font-size: 0.8rem;'>
        Flipkart Gridlock Hackathon 2.0 — Round 2
    </p>
</div>
""", unsafe_allow_html=True)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DATA HELPERS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VIOLATION_SEVERITY = {
    "DOUBLE PARKING": 10,
    "PARKING OPPOSITE TO ANOTHER PARKED VEHICLE": 9,
    "PARKING IN A MAIN ROAD": 8,
    "PARKING NEAR ROAD CROSSING": 8,
    "PARKING NEAR BUSTOP/SCHOOL/HOSPITAL ETC": 7,
    "NO PARKING": 5,
    "WRONG PARKING": 4,
    "DEFECTIVE NUMBER PLATE": 1,
}
VEHICLE_SIZE = {
    "HGV": 10, "TANKER": 10,
    "BUS": 9,
    "MAXI-CAB": 7, "LGV": 7,
    "VAN": 6,
    "CAR": 5, "GOODS AUTO": 5,
    "PASSENGER AUTO": 4,
    "MOTOR CYCLE": 2, "SCOOTER": 2,
    "MOPED": 1,
}
def parse_violations(v):
    """Parse the violation_type JSON-like string into a clean list."""
    if pd.isna(v):
        return []
    try:
        items = str(v).strip("[]").replace('""', "").replace('"', "").split(",")
        return [item.strip() for item in items if item.strip()]
    except Exception:
        return []
def get_max_severity(violations_list):
    """Return the highest severity score from a list of violation strings."""
    if not violations_list:
        return 3
    return max(VIOLATION_SEVERITY.get(v, 3) for v in violations_list)
def get_vehicle_size(vtype):
    if pd.isna(vtype):
        return 3
    return VEHICLE_SIZE.get(str(vtype).strip().upper(), 3)
def compute_time_factor(hour, is_weekend):
    if hour in (8, 9, 10) or hour in (17, 18, 19):
        factor = 3.0
    elif hour in (7, 11, 16, 20):
        factor = 2.0
    elif 11 <= hour <= 16:
        factor = 1.5
    elif 21 <= hour <= 23:
        factor = 1.0
    else:
        factor = 0.5
    if is_weekend:
        factor *= 0.7
    return factor
@st.cache_data(show_spinner="Loading & processing 298K violation records…")
def load_and_process_data(path: str) -> pd.DataFrame:
    """Load and feature-engineer the BTP violation dataset."""
    df = pd.read_csv(path, low_memory=False)
    # ── datetime features ──
    df["created_datetime"] = pd.to_datetime(df["created_datetime"], errors="coerce")
    df["hour"] = df["created_datetime"].dt.hour
    df["day_of_week"] = df["created_datetime"].dt.day_name()
    df["day_num"] = df["created_datetime"].dt.dayofweek  # Monday=0
    df["month"] = df["created_datetime"].dt.month
    df["month_name"] = df["created_datetime"].dt.month_name()
    df["is_rush_hour"] = df["hour"].apply(
        lambda h: 1 if (7 <= h <= 10) or (16 <= h <= 20) else 0
    )
    df["is_weekend"] = df["day_num"].apply(lambda d: 1 if d >= 5 else 0)
    # ── violation parsing ──
    df["violation_list"] = df["violation_type"].apply(parse_violations)
    df["num_violations"] = df["violation_list"].apply(len)
    # ── scoring ──
    df["violation_severity"] = df["violation_list"].apply(get_max_severity)
    df["vehicle_size_score"] = df["vehicle_type"].apply(get_vehicle_size)
    df["near_junction"] = df["junction_name"].apply(
        lambda j: 0 if pd.isna(j) or str(j).strip().upper() == "NO JUNCTION" else 1
    )
    df["junction_factor"] = df["near_junction"].apply(lambda x: 2.0 if x else 1.0)
    df["time_factor"] = df.apply(
        lambda r: compute_time_factor(r["hour"], r["is_weekend"]), axis=1
    )
    # ── CIS ──
    raw_cis = (
        df["violation_severity"]
        * df["vehicle_size_score"]
        * df["time_factor"]
        * df["junction_factor"]
    )
    cis_min, cis_max = raw_cis.min(), raw_cis.max()
    df["cis"] = (
        ((raw_cis - cis_min) / (cis_max - cis_min) * 100) if cis_max > cis_min else 50
    )
    # ── geo bounds (Bengaluru metro) ──
    df = df[
        (df["latitude"].between(12.5, 13.5)) & (df["longitude"].between(77.0, 78.0))
    ]
    return df
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DATA LOADING  —  fallback to file uploader if CSV not found
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DEFAULT_PATHS = [
    os.path.join(os.path.dirname(__file__), "..", "jan to may police violation_anonymized791b166.csv"),
    os.path.join(os.path.dirname(__file__), "jan to may police violation_anonymized791b166.csv"),
    r"C:\Users\kriti\Downloads\jan to may police violation_anonymized791b166.csv",
]
data_path = None
for p in DEFAULT_PATHS:
    if os.path.isfile(p):
        data_path = p
        break
df = None
if data_path:
    try:
        df = load_and_process_data(data_path)
    except Exception as e:
        st.error(f"Error loading data: {e}")
if df is None:
    st.markdown(
        "<div class='glass-panel' style='text-align:center; margin: 40px auto; max-width: 600px;'>"
        "<p style='color:#bbb; font-size:1.1rem;'>📂 Dataset not found at default location.</p>"
        "<p style='color:#888;'>Upload the CSV file below to get started.</p></div>",
        unsafe_allow_html=True,
    )
    uploaded = st.file_uploader(
        "Upload BTP violation CSV", type=["csv"], label_visibility="collapsed"
    )
    if uploaded is not None:
        try:
            # Save temporarily so caching works
            tmp_path = os.path.join(os.path.dirname(__file__), "_uploaded_data.csv")
            with open(tmp_path, "wb") as f:
                f.write(uploaded.getbuffer())
            df = load_and_process_data(tmp_path)
        except Exception as e:
            st.error(f"Error processing uploaded file: {e}")
    if df is None:
        st.stop()
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# COLOUR PALETTE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
GRADIENT_COLORS = [
    "#6C63FF", "#7C6FFF", "#8B7BFF", "#9B87FF", "#AA93FF",
    "#B9A0FF", "#C5ADFF", "#00D2FF", "#00BFFF", "#00AAFF",
    "#0095FF", "#0080FF", "#006BFF", "#0056FF", "#0041FF",
]
ACCENT_SEQ = ["#6C63FF", "#00D2FF", "#7C4DFF", "#FF6B6B", "#FFD93D",
              "#6BCB77", "#4D96FF", "#FF6B9D", "#C084FC", "#22D3EE"]
PLOTLY_TEMPLATE = "plotly_dark"
CHART_BG = "rgba(0,0,0,0)"
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# HELPER: Plotly default layout updates
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def _style_fig(fig, height=420):
    fig.update_layout(
        template=PLOTLY_TEMPLATE,
        paper_bgcolor=CHART_BG,
        plot_bgcolor=CHART_BG,
        font=dict(family="Inter", color="#bbb"),
        margin=dict(l=20, r=20, t=50, b=20),
        height=height,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=11, color="#aaa"),
        ),
    )
    return fig
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# CACHED AGGREGATIONS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
@st.cache_data
def station_counts(_df):
    return _df["police_station"].value_counts().head(15)
@st.cache_data
def vehicle_counts(_df):
    return _df["vehicle_type"].value_counts().head(10)
@st.cache_data
def hourly_counts(_df):
    return _df.groupby("hour").size().reindex(range(24), fill_value=0)
@st.cache_data
def dow_counts(_df):
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    vc = _df["day_of_week"].value_counts()
    return vc.reindex(order).fillna(0).astype(int)
@st.cache_data
def violation_type_counts(_df):
    cnt = Counter()
    for vlist in _df["violation_list"]:
        for v in vlist:
            cnt[v] += 1
    return pd.Series(cnt).sort_values(ascending=False).head(15)
@st.cache_data
def hour_dow_pivot(_df):
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    pivot = _df.groupby(["hour", "day_of_week"]).size().unstack(fill_value=0)
    pivot = pivot.reindex(columns=order, fill_value=0).reindex(range(24), fill_value=0)
    return pivot
@st.cache_data
def enforcement_table(_df):
    """Compute station-level EPI scores."""
    agg = _df.groupby("police_station").agg(
        total_cis=("cis", "sum"),
        avg_cis=("cis", "mean"),
        violation_count=("id", "size"),
        rush_hour_pct=("is_rush_hour", "mean"),
    ).reset_index()
    agg["rush_hour_pct"] = (agg["rush_hour_pct"] * 100).round(1)
    # Normalize components for EPI
    def norm(s):
        mn, mx = s.min(), s.max()
        return (s - mn) / (mx - mn) * 100 if mx > mn else 50
    agg["norm_total_cis"] = norm(agg["total_cis"])
    agg["norm_count"] = norm(agg["violation_count"])
    agg["norm_avg_cis"] = norm(agg["avg_cis"] * 100)
    agg["epi"] = (
        0.4 * agg["norm_total_cis"]
        + 0.3 * agg["norm_count"]
        + 0.3 * agg["norm_avg_cis"]
    )
    epi_min, epi_max = agg["epi"].min(), agg["epi"].max()
    agg["epi"] = (
        ((agg["epi"] - epi_min) / (epi_max - epi_min) * 100)
        if epi_max > epi_min
        else 50
    )
    agg = agg.sort_values("epi", ascending=False).reset_index(drop=True)
    agg.index += 1
    return agg
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TABS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 Overview",
    "🗺️ Heatmap",
    "📊 Analytics",
    "🎯 Enforcement",
    "💰 Impact",
])
# ╔═══════════════════════════════════════════════════════════════════╗
# ║  TAB 1 — OVERVIEW                                               ║
# ╚═══════════════════════════════════════════════════════════════════╝
with tab1:
    st.markdown(
        "<p class='section-header'>Dashboard Overview</p>"
        "<p class='section-sub'>Key metrics from ~298K real BTP parking violation records</p>",
        unsafe_allow_html=True,
    )
    # ── KPIs ──
    total_violations = len(df)
    top_station = df["police_station"].value_counts().idxmax()
    rush_pct = df["is_rush_hour"].mean() * 100
    unique_locs = df["location"].nunique()
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""<div class='kpi-card'>
                <div class='kpi-label'>Total Violations</div>
                <div class='kpi-value'>{total_violations:,}</div>
                <div class='kpi-sub'>Jan – May records</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""<div class='kpi-card'>
                <div class='kpi-label'>Top Hotspot Station</div>
                <div class='kpi-value' style='font-size:1.45rem;'>{top_station}</div>
                <div class='kpi-sub'>{df["police_station"].value_counts().iloc[0]:,} violations</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""<div class='kpi-card'>
                <div class='kpi-label'>Rush Hour %</div>
                <div class='kpi-value'>{rush_pct:.1f}%</div>
                <div class='kpi-sub'>7–10 AM & 4–8 PM</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""<div class='kpi-card'>
                <div class='kpi-label'>Unique Locations</div>
                <div class='kpi-value'>{unique_locs:,}</div>
                <div class='kpi-sub'>Distinct addresses</div>
            </div>""",
            unsafe_allow_html=True,
        )
    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
    # ── Charts ──
    col_left, col_right = st.columns([1.2, 1])
    with col_left:
        sc = station_counts(df)
        n_bars = len(sc)
        bar_colors = [
            f"rgba({108 + int(i * 147 / n_bars)}, {99 - int(i * 20 / n_bars)}, 255, 0.85)"
            for i in range(n_bars)
        ][::-1]
        fig_stations = go.Figure(
            go.Bar(
                x=sc.values[::-1],
                y=sc.index[::-1],
                orientation="h",
                marker=dict(color=bar_colors, line=dict(width=0)),
                text=sc.values[::-1],
                textposition="outside",
                textfont=dict(size=11, color="#aaa"),
            )
        )
        fig_stations.update_layout(
            title=dict(text="Top 15 Police Stations by Violations", font=dict(size=15, color="#ddd")),
            xaxis_title=None,
            yaxis_title=None,
        )
        _style_fig(fig_stations, 500)
        st.plotly_chart(fig_stations, use_container_width=True)
    with col_right:
        vc = vehicle_counts(df)
        fig_veh = go.Figure(
            go.Pie(
                labels=vc.index,
                values=vc.values,
                hole=0.52,
                marker=dict(colors=ACCENT_SEQ[: len(vc)]),
                textinfo="label+percent",
                textfont=dict(size=11, color="#ddd"),
                hoverinfo="label+value+percent",
            )
        )
        fig_veh.update_layout(
            title=dict(text="Vehicle Type Distribution", font=dict(size=15, color="#ddd")),
            showlegend=False,
        )
        _style_fig(fig_veh, 500)
        st.plotly_chart(fig_veh, use_container_width=True)
# ╔═══════════════════════════════════════════════════════════════════╗
# ║  TAB 2 — HEATMAP                                                ║
# ╚═══════════════════════════════════════════════════════════════════╝
with tab2:
    st.markdown(
        "<p class='section-header'>Violation Heatmap — Bengaluru</p>"
        "<p class='section-sub'>Spatial density of parking violations across the city</p>",
        unsafe_allow_html=True,
    )
    # ── Filters ──
    with st.expander("🔧 **Filters**", expanded=False):
        fc1, fc2, fc3 = st.columns(3)
        with fc1:
            all_stations = sorted(df["police_station"].dropna().unique())
            sel_stations = st.multiselect(
                "Police Station", all_stations, default=[], key="map_stations"
            )
        with fc2:
            hour_range = st.slider(
                "Hour Range", 0, 23, (0, 23), key="map_hours"
            )
        with fc3:
            sev_options = ["All", "High (≥7)", "Medium (4-6)", "Low (≤3)"]
            sev_choice = st.selectbox("Violation Severity", sev_options, key="map_sev")
    map_df = df.copy()
    if sel_stations:
        map_df = map_df[map_df["police_station"].isin(sel_stations)]
    map_df = map_df[(map_df["hour"] >= hour_range[0]) & (map_df["hour"] <= hour_range[1])]
    if sev_choice == "High (≥7)":
        map_df = map_df[map_df["violation_severity"] >= 7]
    elif sev_choice == "Medium (4-6)":
        map_df = map_df[map_df["violation_severity"].between(4, 6)]
    elif sev_choice == "Low (≤3)":
        map_df = map_df[map_df["violation_severity"] <= 3]
    st.markdown(
        f"<p style='color:#888; font-size:0.85rem;'>Showing <b style='color:#00D2FF;'>"
        f"{len(map_df):,}</b> records (sampled to 30K for rendering)</p>",
        unsafe_allow_html=True,
    )
    # ── Folium map ──
    try:
        import folium
        from folium.plugins import HeatMap
        from streamlit_folium import st_folium
        heat_sample = map_df.dropna(subset=["latitude", "longitude"])
        if len(heat_sample) > 30000:
            heat_sample = heat_sample.sample(30000, random_state=42)
        m = folium.Map(
            location=[12.9716, 77.5946],
            zoom_start=12,
            tiles="CartoDB dark_matter",
            control_scale=True,
        )
        heat_data = heat_sample[["latitude", "longitude"]].values.tolist()
        HeatMap(
            heat_data,
            radius=10,
            blur=15,
            max_zoom=15,
            gradient={0.2: "#0000FF", 0.4: "#00D2FF", 0.6: "#6C63FF", 0.8: "#FF6B6B", 1.0: "#FF0000"},
        ).add_to(m)
        st_folium(m, width=None, height=560, returned_objects=[])
    except ImportError:
        st.warning(
            "Install `folium` and `streamlit-folium` to see the heatmap:\n\n"
            "`pip install folium streamlit-folium`"
        )
# ╔═══════════════════════════════════════════════════════════════════╗
# ║  TAB 3 — ANALYTICS                                              ║
# ╚═══════════════════════════════════════════════════════════════════╝
with tab3:
    st.markdown(
        "<p class='section-header'>Deep-Dive Analytics</p>"
        "<p class='section-sub'>Temporal patterns and violation type breakdown</p>",
        unsafe_allow_html=True,
    )
    # ── Row 1 ──
    a1, a2 = st.columns(2)
    with a1:
        hc = hourly_counts(df)
        rush_hours = set(range(7, 11)) | set(range(16, 21))
        bar_clr = ["#FF4B4B" if h in rush_hours else "#6C63FF" for h in range(24)]
        fig_hour = go.Figure(
            go.Bar(
                x=list(range(24)),
                y=hc.values,
                marker=dict(color=bar_clr, line=dict(width=0)),
                text=hc.values,
                textposition="outside",
                textfont=dict(size=9, color="#888"),
            )
        )
        fig_hour.update_layout(
            title=dict(text="Violations by Hour of Day", font=dict(size=14, color="#ddd")),
            xaxis=dict(title="Hour", dtick=1),
            yaxis_title="Count",
            annotations=[
                dict(
                    x=8.5, y=hc.max() * 1.1, text="🔴 Rush Hours",
                    showarrow=False, font=dict(color="#FF4B4B", size=10),
                )
            ],
        )
        _style_fig(fig_hour, 400)
        st.plotly_chart(fig_hour, use_container_width=True)
    with a2:
        dc = dow_counts(df)
        fig_dow = go.Figure(
            go.Bar(
                x=dc.index,
                y=dc.values,
                marker=dict(
                    color=["#6C63FF"] * 5 + ["#00D2FF"] * 2,
                    line=dict(width=0),
                ),
                text=dc.values,
                textposition="outside",
                textfont=dict(size=10, color="#888"),
            )
        )
        fig_dow.update_layout(
            title=dict(text="Violations by Day of Week", font=dict(size=14, color="#ddd")),
            xaxis_title=None,
            yaxis_title="Count",
        )
        _style_fig(fig_dow, 400)
        st.plotly_chart(fig_dow, use_container_width=True)
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    # ── Row 2 ──
    b1, b2 = st.columns(2)
    with b1:
        vtc = violation_type_counts(df)
        n_vt = len(vtc)
        vt_colors = [
            f"rgba({108 + int(i * 100 / max(n_vt, 1))}, {99 + int(i * 60 / max(n_vt, 1))}, 255, 0.85)"
            for i in range(n_vt)
        ][::-1]
        fig_vt = go.Figure(
            go.Bar(
                x=vtc.values[::-1],
                y=vtc.index[::-1],
                orientation="h",
                marker=dict(color=vt_colors, line=dict(width=0)),
                text=vtc.values[::-1],
                textposition="outside",
                textfont=dict(size=10, color="#aaa"),
            )
        )
        fig_vt.update_layout(
            title=dict(text="Violation Type Breakdown", font=dict(size=14, color="#ddd")),
            xaxis_title="Count",
            yaxis_title=None,
        )
        _style_fig(fig_vt, 450)
        st.plotly_chart(fig_vt, use_container_width=True)
    with b2:
        pivot = hour_dow_pivot(df)
        fig_hm = go.Figure(
            go.Heatmap(
                z=pivot.values,
                x=pivot.columns,
                y=[f"{h:02d}:00" for h in pivot.index],
                colorscale=[
                    [0, "#0E1117"],
                    [0.25, "#2a1a5e"],
                    [0.5, "#6C63FF"],
                    [0.75, "#00D2FF"],
                    [1.0, "#FF4B4B"],
                ],
                hovertemplate="Day: %{x}<br>Hour: %{y}<br>Violations: %{z}<extra></extra>",
                colorbar=dict(title="Count", tickfont=dict(color="#888")),
            )
        )
        fig_hm.update_layout(
            title=dict(text="Hour × Day Heatmap", font=dict(size=14, color="#ddd")),
            xaxis_title=None,
            yaxis=dict(title=None, autorange="reversed"),
        )
        _style_fig(fig_hm, 450)
        st.plotly_chart(fig_hm, use_container_width=True)
# ╔═══════════════════════════════════════════════════════════════════╗
# ║  TAB 4 — ENFORCEMENT PRIORITY                                   ║
# ╚═══════════════════════════════════════════════════════════════════╝
with tab4:
    st.markdown(
        "<p class='section-header'>Enforcement Priority Command Center</p>"
        "<p class='section-sub'>Stations ranked by Enforcement Priority Index (EPI) "
        "— combining congestion impact, volume, and severity</p>",
        unsafe_allow_html=True,
    )
    enf = enforcement_table(df)
    top20 = enf.head(20).copy()
    # ── Styled dataframe ──
    display_df = top20[
        ["police_station", "epi", "violation_count", "avg_cis", "rush_hour_pct"]
    ].copy()
    display_df.columns = ["Station", "EPI Score", "Violations", "Avg CIS", "Rush Hour %"]
    display_df.insert(0, "Rank", range(1, len(display_df) + 1))
    display_df["Avg CIS"] = display_df["Avg CIS"].round(1)
    display_df["EPI Score"] = display_df["EPI Score"].round(1)
    st.dataframe(
        display_df,
        column_config={
            "Rank": st.column_config.NumberColumn("Rank", width="small"),
            "Station": st.column_config.TextColumn("Station", width="medium"),
            "EPI Score": st.column_config.ProgressColumn(
                "EPI Score", min_value=0, max_value=100, format="%.1f"
            ),
            "Violations": st.column_config.NumberColumn("Violations", format="%d"),
            "Avg CIS": st.column_config.NumberColumn("Avg CIS", format="%.1f"),
            "Rush Hour %": st.column_config.NumberColumn("Rush Hour %", format="%.1f%%"),
        },
        hide_index=True,
        use_container_width=True,
        height=740,
    )
    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
    # ── EPI bar chart ──
    top15_enf = enf.head(15)
    n_e = len(top15_enf)
    epi_colors = [
        f"rgba({int(255 - i * 12)}, {int(75 + i * 10)}, {int(75 + i * 8)}, 0.9)"
        for i in range(n_e)
    ]
    fig_epi = go.Figure(
        go.Bar(
            x=top15_enf["epi"].values[::-1],
            y=top15_enf["police_station"].values[::-1],
            orientation="h",
            marker=dict(
                color=epi_colors[::-1],
                line=dict(width=0),
            ),
            text=[f"{v:.1f}" for v in top15_enf["epi"].values[::-1]],
            textposition="outside",
            textfont=dict(size=11, color="#ddd"),
        )
    )
    fig_epi.update_layout(
        title=dict(
            text="Top 15 Stations by Enforcement Priority Index",
            font=dict(size=15, color="#ddd"),
        ),
        xaxis_title="EPI Score",
        yaxis_title=None,
    )
    _style_fig(fig_epi, 480)
    st.plotly_chart(fig_epi, use_container_width=True)
    # ── Methodology explainer ──
    with st.expander("📐 **How is EPI calculated?**"):
        st.markdown("""
**Congestion Impact Score (CIS)** per violation:
```
CIS = Violation Severity × Vehicle Size × Time Factor × Junction Factor
```
- **Violation Severity**: Double Parking (10) → Wrong Parking (4)
- **Vehicle Size**: Tanker/HGV (10) → Moped (1)
- **Time Factor**: Peak rush hour (3.0) → Late night (0.5), weekends ×0.7
- **Junction Factor**: Near junction (2.0) vs. no junction (1.0)
**Enforcement Priority Index (EPI)** per station:
```
EPI = 0.4 × Norm(Total CIS) + 0.3 × Norm(Violation Count) + 0.3 × Norm(Avg CIS)
```
All scores normalized to 0–100 scale.
        """)
# ╔═══════════════════════════════════════════════════════════════════╗
# ║  TAB 5 — ECONOMIC IMPACT                                        ║
# ╚═══════════════════════════════════════════════════════════════════╝
with tab5:
    st.markdown(
        "<p class='section-header'>Economic Impact Calculator</p>"
        "<p class='section-sub'>Quantify the economic cost of parking-induced congestion</p>",
        unsafe_allow_html=True,
    )
    # ── Inputs ──
    inp1, inp2 = st.columns(2)
    with inp1:
        reduction_pct = st.slider(
            "🔽 Enforcement Reduction %",
            min_value=10,
            max_value=50,
            value=30,
            step=5,
            help="Estimated % reduction in violations through targeted enforcement",
        )
    with inp2:
        time_value = st.number_input(
            "⏱️ Value of Time (₹/hour)",
            min_value=50,
            max_value=1000,
            value=200,
            step=50,
            help="Average economic value of one person-hour lost in congestion",
        )
    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
    # ── Calculations ──
    date_range_days = (df["created_datetime"].max() - df["created_datetime"].min()).days
    date_range_days = max(date_range_days, 1)
    avg_daily = len(df) / date_range_days
    # Each violation ~ 0.5 person-hours of congestion delay (conservative estimate)
    delay_per_violation = 0.5
    daily_cost = avg_daily * delay_per_violation * time_value
    annual_cost = daily_cost * 365
    annual_savings = annual_cost * reduction_pct / 100
    # ── Display cards ──
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(
            f"""<div class='kpi-card'>
                <div class='kpi-label'>Avg Daily Violations</div>
                <div class='kpi-value'>{avg_daily:,.0f}</div>
                <div class='kpi-sub'>Over {date_range_days} days</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            f"""<div class='impact-card'>
                <div class='kpi-label'>Daily Congestion Cost</div>
                <div class='kpi-value'>₹{daily_cost:,.0f}</div>
                <div class='kpi-sub'>Est. delay cost</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f"""<div class='impact-card'>
                <div class='kpi-label'>Annual Cost</div>
                <div class='kpi-value'>₹{annual_cost / 1e7:,.1f} Cr</div>
                <div class='kpi-sub'>Projected yearly</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with m4:
        st.markdown(
            f"""<div class='savings-card'>
                <div class='kpi-label'>Potential Savings</div>
                <div class='kpi-value'>₹{annual_savings / 1e7:,.1f} Cr</div>
                <div class='kpi-sub'>At {reduction_pct}% reduction</div>
            </div>""",
            unsafe_allow_html=True,
        )
    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
    # ── Cost by station chart ──
    station_agg = (
        df.groupby("police_station")
        .agg(violation_count=("id", "size"), avg_severity=("violation_severity", "mean"))
        .reset_index()
    )
    station_agg["est_daily"] = station_agg["violation_count"] / date_range_days
    station_agg["daily_cost"] = station_agg["est_daily"] * delay_per_violation * time_value
    station_agg = station_agg.sort_values("daily_cost", ascending=False).head(15)
    n_sc = len(station_agg)
    cost_colors = [
        f"rgba({int(255 - i * 8)}, {int(75 + i * 12)}, {int(75 + i * 6)}, 0.9)"
        for i in range(n_sc)
    ]
    fig_cost = go.Figure(
        go.Bar(
            x=station_agg["daily_cost"].values[::-1],
            y=station_agg["police_station"].values[::-1],
            orientation="h",
            marker=dict(color=cost_colors[::-1], line=dict(width=0)),
            text=[f"₹{v:,.0f}" for v in station_agg["daily_cost"].values[::-1]],
            textposition="outside",
            textfont=dict(size=10, color="#ddd"),
        )
    )
    fig_cost.update_layout(
        title=dict(
            text="Estimated Daily Congestion Cost — Top 15 Stations",
            font=dict(size=15, color="#ddd"),
        ),
        xaxis_title="Daily Cost (₹)",
        yaxis_title=None,
    )
    _style_fig(fig_cost, 480)
    st.plotly_chart(fig_cost, use_container_width=True)
    # ── Assumptions ──
    with st.expander("📋 **Assumptions & Methodology**"):
        st.markdown(f"""
| Parameter | Value |
|-----------|-------|
| Delay per violation | {delay_per_violation} person-hours |
| Value of time | ₹{time_value}/hour |
| Data period | {date_range_days} days |
| Enforcement reduction | {reduction_pct}% |
**Model**: Each parking violation is estimated to cause **{delay_per_violation} person-hours**
of cumulative congestion delay (accounting for cascading effects on traffic flow).
The economic cost = violations × delay × value-of-time.
Savings assume targeted enforcement at high-EPI stations reduces violations by the selected percentage.
        """)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# FOOTER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown(
    """<div style='text-align:center; padding: 40px 0 20px 0; border-top: 1px solid rgba(108,99,255,0.1); margin-top: 40px;'>
        <p style='color:#444; font-size:0.78rem;'>
            Built with ❤️ for Flipkart Gridlock Hackathon 2.0 — ParkWatch AI
            &nbsp;|&nbsp; Powered by Streamlit, Plotly & Folium
        </p>
    </div>""",
    unsafe_allow_html=True,
)
