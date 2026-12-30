from pathlib import Path
import warnings

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy.stats import norm
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import streamlit as st

warnings.filterwarnings("ignore")

# ==============================================================================
# 1. PAGE CONFIG & EXECUTIVE CX DESIGN SYSTEM
# ==============================================================================
st.set_page_config(
    page_title="Supervisor & QA Command Center",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

BRAND_PALETTE = {
    "accent": "#C10C79",      # Primary Magenta Accent
    "highlight": "#FF0082",   # Vibrant Highlight
    "plum": "#5B1A78",        # Deep Plum / Purple
    "plum_dark": "#2D0B42",   # Executive Deep Plum
    "charcoal": "#1F1D2B",    # Primary Text
    "muted": "#6B677A",       # Secondary Labels
    "ghost": "#E6DFEC",       # Faded "Before" Baseline Bars
    "ghost_line": "#B8A9C9",  # Dashed Ghost Outline
    "positive": "#00A878",    # Emerald-Teal (CSAT / Improvement)
    "negative": "#D90452",    # Crimson-Magenta (DSAT / High Risk)
    "warning": "#F59E0B",     # Amber (SLA Guardrail / Watch)
    "indigo": "#6366F1",      # Secondary Accent
    "grid": "#ECE7F2",        # Subtle Lavender-Tinted Gridlines
}

BENCHMARKS_2026 = {
    "csat_floor": 80.0,
    "csat_anchor": 88.0,
    "csat_top": 94.0,
    "fcr_floor": 65.0,
    "fcr_anchor": 75.0,
    "fcr_top": 85.0,
    "sla_floor": 75.0,
    "sla_anchor": 82.0,
    "sla_top": 90.0,
}

st.markdown(
    """
<style>
    /* Page Canvas */
    .block-container {
        padding-top: 1.15rem;
        padding-bottom: 2.5rem;
        max-width: 1460px;
    }

    /* Executive Gradient Header Banner */
    .exec-hero {
        background: linear-gradient(135deg, #2D0B42 0%, #6A126B 52%, #C10C79 100%);
        padding: 1.45rem 1.85rem;
        border-radius: 16px;
        color: #FFFFFF;
        margin-bottom: 1.25rem;
        box-shadow: 0 10px 28px rgba(91, 26, 120, 0.16);
    }
    .exec-hero-eyebrow {
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        color: #F9A8D4;
        margin-bottom: 0.25rem;
    }
    .exec-hero-title {
        font-size: 1.7rem;
        font-weight: 800;
        margin: 0;
        line-height: 1.2;
        color: #FFFFFF;
    }
    .exec-hero-sub {
        font-size: 0.92rem;
        color: rgba(255, 255, 255, 0.88);
        margin-top: 0.35rem;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #EAE4F2;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #4A1063;
    }

    /* KPI Metric Cards */
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #EAE4F2;
        border-left: 4px solid #C10C79;
        border-radius: 12px;
        padding: 14px 18px;
        box-shadow: 0 2px 8px rgba(45, 11, 66, 0.04);
    }
    [data-testid="stMetricLabel"] {
        color: #6B677A;
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    [data-testid="stMetricValue"] {
        color: #1F1D2B;
        font-size: 1.7rem;
        font-weight: 800;
    }

    /* Pill Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background-color: #F1ECF6;
        padding: 6px;
        border-radius: 12px;
        margin-bottom: 0.75rem;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 8px 18px;
        font-weight: 600;
        color: #5C5470;
        background-color: transparent;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #5B1A78 0%, #C10C79 100%) !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 12px rgba(193, 12, 121, 0.24);
    }

    /* Plotly Chart Cards */
    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #EAE4F2;
        border-radius: 14px;
        padding: 10px 12px;
        box-shadow: 0 2px 10px rgba(45, 11, 66, 0.04);
    }

    /* Callout / Insight Boxes */
    .insight-card {
        background-color: #FFFFFF;
        border: 1px solid #EAE4F2;
        border-left: 4px solid #5B1A78;
        border-radius: 12px;
        padding: 14px 18px;
        margin: 0.5rem 0 1rem 0;
        color: #1F1D2B;
        font-size: 0.92rem;
        line-height: 1.5;
        box-shadow: 0 2px 8px rgba(45, 11, 66, 0.03);
    }
    .insight-card strong {
        color: #4A1063;
    }

    /* Section Label */
    .section-eyebrow {
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.09em;
        text-transform: uppercase;
        color: #C10C79;
        margin-top: 0.5rem;
        margin-bottom: 0.15rem;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #5B1A78 0%, #C10C79 100%);
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
        font-weight: 600;
    }
    .stButton > button:hover {
        opacity: 0.92;
        color: #FFFFFF;
    }
</style>
""",
    unsafe_allow_html=True,
)


def apply_brand_theme(fig: go.Figure, title: str | None = None, height: int = 390) -> go.Figure:
    """Applies unified executive styling to every Plotly chart."""
    fig.update_layout(
        template="plotly_white",
        title=dict(
            text=title,
            font=dict(size=15, color=BRAND_PALETTE["plum"], family="Inter, -apple-system, sans-serif"),
            x=0.01,
            xanchor="left",
        )
        if title
        else None,
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, -apple-system, sans-serif", color=BRAND_PALETTE["charcoal"], size=12),
        colorway=[
            BRAND_PALETTE["plum"],
            BRAND_PALETTE["accent"],
            BRAND_PALETTE["positive"],
            BRAND_PALETTE["warning"],
            BRAND_PALETTE["indigo"],
        ],
        margin=dict(l=35, r=24, t=54 if title else 26, b=36),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(0,0,0,0)",
        ),
        hoverlabel=dict(bgcolor="#1F1D2B", font_color="#FFFFFF", font_size=12),
    )
    fig.update_xaxes(showgrid=False, linecolor=BRAND_PALETTE["grid"], tickfont=dict(color=BRAND_PALETTE["muted"]))
    fig.update_yaxes(gridcolor=BRAND_PALETTE["grid"], zeroline=False, tickfont=dict(color=BRAND_PALETTE["muted"]))
    return fig


def calc_sigma(dsat_rate: float) -> tuple[float, int]:
    """Converts DSAT rate (0..1) into Six Sigma level (with 1.5σ shift) and DPMO."""
    r = float(np.clip(dsat_rate, 1e-6, 1.0 - 1e-6))
    dpmo = int(round(r * 1_000_000))
    sigma = float(norm.ppf(1.0 - r) + 1.5)
    return sigma, dpmo


def pick_col(df: pd.DataFrame, candidates: list[str]) -> str | None:
    """Case-insensitive helper to resolve column aliases safely across checkpoints."""
    lower_map = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand in df.columns:
            return cand
        if cand.lower() in lower_map:
            return lower_map[cand.lower()]
    return None


# ==============================================================================
# 2. DATA & MODEL LOADING (CACHED)
# ==============================================================================
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_CANDIDATES = [
    BASE_DIR / "data" / "processed" / "04_nlp_enriched_data.parquet",
    BASE_DIR / "data" / "processed" / "03_feature_engineered_data.parquet",
    BASE_DIR / "data" / "processed" / "02_cleaned_support_data.parquet",
]
OPS_MODEL_PATH = BASE_DIR / "models" / "lgbm_operational_presurvey.joblib"
NLP_MODEL_PATH = BASE_DIR / "models" / "lgbm_qa_triage_nlp.joblib"


@st.cache_data(show_spinner="Loading operational dataset...")
def load_data() -> tuple[pd.DataFrame, str]:
    for path in DATA_CANDIDATES:
        if path.exists():
            df = pd.read_parquet(path)
            return standardize_frame(df), path.name
    return pd.DataFrame(), ""


def standardize_frame(raw: pd.DataFrame) -> pd.DataFrame:
    """Creates canonical helper columns while preserving all original columns."""
    df = raw.copy()

    col_csat = pick_col(df, ["CSAT Score", "csat_score"])
    col_dsat = pick_col(df, ["is_dsat", "dsat_flag", "dsat"])
    col_top2 = pick_col(df, ["is_csat_top2", "csat_top2", "is_satisfied"])
    col_fcr = pick_col(df, ["fcr_proxy", "is_fcr_proxy", "fcr_flag"])
    col_frt = pick_col(df, ["frt_minutes", "response_time_minutes", "frt_min"])
    col_sla15 = pick_col(df, ["sla_15m_met", "is_sla_15m", "within_15m_sla"])
    col_chan = pick_col(df, ["channel_name", "channel"])
    col_shift = pick_col(df, ["Agent Shift", "agent_shift", "shift"])
    col_tenure = pick_col(df, ["Tenure Bucket", "tenure_bucket"])
    col_subcat = pick_col(df, ["Sub-category", "sub_category", "subcategory"])
    col_sup = pick_col(df, ["Supervisor", "supervisor"])
    col_agent = pick_col(df, ["Agent_name", "agent_name", "agent"])
    col_price = pick_col(df, ["Item_price", "item_price"])
    col_date = pick_col(df, ["issue_reported_date", "Issue_reported at", "issue_date"])
    col_vader = pick_col(df, ["vader_compound", "sentiment_score"])
    col_remark = pick_col(df, ["Customer Remarks", "customer_remarks"])
    col_oof = pick_col(df, ["oof_expected_dsat_prob", "expected_dsat_prob", "pred_dsat_prob"])

    if col_csat is not None:
        df["_csat_score"] = pd.to_numeric(df[col_csat], errors="coerce")
    else:
        df["_csat_score"] = np.nan

    df["_is_dsat"] = (
        df[col_dsat].astype(int)
        if col_dsat is not None
        else (df["_csat_score"] <= 2).astype(int)
    )
    df["_is_top2"] = (
        df[col_top2].astype(int)
        if col_top2 is not None
        else (df["_csat_score"] >= 4).astype(int)
    )
    df["_fcr"] = (
        df[col_fcr].astype(int)
        if col_fcr is not None
        else df["_is_top2"].astype(int)
    )
    df["_frt"] = pd.to_numeric(df[col_frt], errors="coerce") if col_frt is not None else np.nan
    df["_sla15"] = (
        df[col_sla15].astype(int)
        if col_sla15 is not None
        else ((df["_frt"] >= 0) & (df["_frt"] <= 15)).astype(int)
    )
    df["_channel"] = df[col_chan].astype(str) if col_chan is not None else "Unknown"
    df["_shift"] = df[col_shift].astype(str) if col_shift is not None else "Unknown"
    df["_tenure"] = df[col_tenure].astype(str) if col_tenure is not None else "Unknown"
    df["_subcat"] = df[col_subcat].astype(str) if col_subcat is not None else "Unknown"
    df["_supervisor"] = df[col_sup].astype(str) if col_sup is not None else "Unknown"
    df["_agent"] = df[col_agent].astype(str) if col_agent is not None else "Unknown"
    df["_price"] = pd.to_numeric(df[col_price], errors="coerce") if col_price is not None else np.nan

    if col_date is not None:
        df["_date"] = pd.to_datetime(df[col_date], errors="coerce", dayfirst=True).dt.date
    else:
        df["_date"] = pd.NaT

    df["_vader"] = pd.to_numeric(df[col_vader], errors="coerce") if col_vader is not None else np.nan
    df["_remark"] = df[col_remark].fillna("").astype(str) if col_remark is not None else ""
    df["_has_remark"] = df["_remark"].str.strip().ne("")

    # FRT Buckets (15-min SLA cliff)
    frt_bins = [-np.inf, -0.001, 2, 5, 15, 60, 1440, np.inf]
    frt_labels = ["Negative/Data", "<=2m", "3-5m", "6-15m", "16-60m", "1-24h", ">24h"]
    df["_frt_bucket"] = pd.cut(df["_frt"], bins=frt_bins, labels=frt_labels).astype(str)

    # Expected DSAT probability (use saved OOF if present, else compute clean empirical case-mix baseline)
    if col_oof is not None and df[col_oof].notna().mean() > 0.5:
        df["_exp_dsat"] = pd.to_numeric(df[col_oof], errors="coerce").fillna(df["_is_dsat"].mean())
    else:
        grp_rate = df.groupby(["_channel", "_subcat", "_shift"])["_is_dsat"].transform("mean")
        df["_exp_dsat"] = grp_rate.fillna(df["_is_dsat"].mean())

    # Top-4 Pareto flag
    top4_subcats = (
        df.loc[df["_is_dsat"] == 1, "_subcat"].value_counts().head(4).index.tolist()
    )
    df["_is_top4"] = df["_subcat"].isin(top4_subcats).astype(int)
    df["_is_vip"] = (df["_price"] > 5000).astype(int)
    df["_is_trainee"] = df["_tenure"].str.contains("On Job Training|0-30", case=False, na=False).astype(int)

    return df


@st.cache_resource
def load_models():
    ops_model = joblib.load(OPS_MODEL_PATH) if OPS_MODEL_PATH.exists() else None
    nlp_model = joblib.load(NLP_MODEL_PATH) if NLP_MODEL_PATH.exists() else None
    return ops_model, nlp_model


@st.cache_data
def build_agent_personas(df: pd.DataFrame) -> pd.DataFrame:
    """Reproduces the k=4 K-Means Agent Coaching Personas on eligible agents (n >= 50)."""
    agg = (
        df.groupby("_agent", as_index=False)
        .agg(
            tickets=("_is_dsat", "size"),
            csat_pct=("_is_top2", lambda s: s.mean() * 100),
            fcr_pct=("_fcr", lambda s: s.mean() * 100),
            sla15_pct=("_sla15", lambda s: s.mean() * 100),
            actual_dsat_pct=("_is_dsat", lambda s: s.mean() * 100),
            exp_dsat_pct=("_exp_dsat", lambda s: s.mean() * 100),
            email_pct=("_channel", lambda s: (s == "Email").mean() * 100),
            supervisor=("_supervisor", lambda s: s.mode().iloc[0] if len(s) else "Unknown"),
        )
    )
    agg["fair_delta_pts"] = agg["exp_dsat_pct"] - agg["actual_dsat_pct"]
    elig = agg[agg["tickets"] >= 50].copy()
    if len(elig) < 10:
        return elig

    feats = ["csat_pct", "fcr_pct", "sla15_pct", "exp_dsat_pct", "fair_delta_pts", "tickets"]
    X_scaled = StandardScaler().fit_transform(elig[feats].fillna(0))
    km = KMeans(n_clusters=4, random_state=42, n_init=20)
    elig["cluster_raw"] = km.fit_predict(X_scaled)

    # Order clusters deterministically from best Fair Delta / CSAT to Priority Coaching Cohort
    order_df = (
        elig.groupby("cluster_raw")
        .agg(csat=("csat_pct", "mean"), tickets=("tickets", "mean"), fair=("fair_delta_pts", "mean"))
        .reset_index()
    )
    # Identify highest-volume high-CSAT as Fast Steady Core, highest fair_delta as Elite Floor Stars, lowest as Priority Coaching
    worst = order_df.sort_values("fair").iloc[0]["cluster_raw"]
    rem = order_df[order_df["cluster_raw"] != worst]
    strained = rem.sort_values("fair").iloc[0]["cluster_raw"]
    top2 = rem[rem["cluster_raw"] != strained]
    fast_core = top2.sort_values("tickets", ascending=False).iloc[0]["cluster_raw"]
    elite = top2[top2["cluster_raw"] != fast_core].iloc[0]["cluster_raw"]

    name_map = {
        elite: "1. Elite Floor Stars",
        fast_core: "2. Fast Steady Core",
        strained: "3. Speed/Queue-Strained",
        worst: "4. Priority Coaching Cohort",
    }
    elig["persona"] = elig["cluster_raw"].map(name_map)

    pca = PCA(n_components=2, random_state=42)
    coords = pca.fit_transform(X_scaled)
    elig["pc1"] = coords[:, 0]
    elig["pc2"] = coords[:, 1]
    return elig


# ==============================================================================
# 3. LOAD ASSETS & HERO HEADER
# ==============================================================================
df_full, loaded_file = load_data()
ops_model, nlp_model = load_models()

st.markdown(
    """
<div class="exec-hero">
    <div class="exec-hero-eyebrow">Contact Center Operations &amp; CX Intelligence</div>
    <div class="exec-hero-title">Supervisor &amp; QA Command Center</div>
    <div class="exec-hero-sub">85,907 Support Interactions • Six Sigma Diagnostics • Fair Case-Mix Scorecards • Live 90-Day Impact Simulator</div>
</div>
""",
    unsafe_allow_html=True,
)

if df_full.empty:
    st.error(
        "Processed parquet dataset not found. Run the analysis notebook first so "
        "`data/processed/04_nlp_enriched_data.parquet` exists in the project directory."
    )
    st.stop()


# ==============================================================================
# 4. SIDEBAR GLOBAL FILTERS & BENCHMARK GUARDRAILS
# ==============================================================================
with st.sidebar:
    st.markdown("### Operational Filters")
    st.caption(f"Source: `{loaded_file}` ({len(df_full):,} rows)")

    channels = sorted(df_full["_channel"].dropna().unique().tolist())
    shifts = sorted(df_full["_shift"].dropna().unique().tolist())
    tenures = sorted(df_full["_tenure"].dropna().unique().tolist())
    supervisors = ["All Supervisors"] + sorted(df_full["_supervisor"].dropna().unique().tolist())

    sel_channels = st.multiselect("Channel", channels, default=channels)
    sel_shifts = st.multiselect("Agent Shift", shifts, default=shifts)
    sel_tenures = st.multiselect("Tenure Bucket", tenures, default=tenures)
    sel_sup_filter = st.selectbox("Supervisor Focus", supervisors, index=0)

    st.markdown("---")
    st.markdown("### 2026 Industry Guardrails")
    st.markdown(
        """
- **CSAT:** 80% Floor · **88% Anchor** · 94% Top
- **FCR:** 65% Floor · **75% Anchor** · 85% Top
- **SLA ≤15m:** 75% Floor · **82% Anchor** · 90% Top
- **AHT Sweet Spot:** 240s – 480s
"""
    )

df = df_full[
    df_full["_channel"].isin(sel_channels)
    & df_full["_shift"].isin(sel_shifts)
    & df_full["_tenure"].isin(sel_tenures)
].copy()

if sel_sup_filter != "All Supervisors":
    df = df[df["_supervisor"] == sel_sup_filter].copy()

if df.empty:
    st.warning("No tickets match the current sidebar filters. Please broaden your selection.")
    st.stop()


# ==============================================================================
# 5. NAVIGATION TABS
# ==============================================================================
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "1. Executive & Six Sigma",
        "2. Live 90-Day Simulator",
        "3. Fair Scorecards & Personas",
        "4. QA NLP & Root Cause",
        "5. Live Ticket Risk Gauge",
    ]
)

# ------------------------------------------------------------------------------
# TAB 1: EXECUTIVE & SIX SIGMA PULSE
# ------------------------------------------------------------------------------
with tab1:
    csat_pct = df["_is_top2"].mean() * 100
    dsat_pct = df["_is_dsat"].mean() * 100
    fcr_pct = df["_fcr"].mean() * 100
    sla15_pct = df["_sla15"].mean() * 100
    sigma_lvl, dpmo = calc_sigma(df["_is_dsat"].mean())

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Top-2 Box CSAT", f"{csat_pct:.2f}%", f"{csat_pct - BENCHMARKS_2026['csat_anchor']:+.2f} pts vs 88%")
    c2.metric("DSAT Defect Rate", f"{dsat_pct:.2f}%", f"{int(df['_is_dsat'].sum()):,} defects", delta_color="inverse")
    c3.metric("FCR Proxy", f"{fcr_pct:.2f}%", f"{fcr_pct - BENCHMARKS_2026['fcr_anchor']:+.2f} pts vs 75%")
    c4.metric("SLA ≤15m Compliance", f"{sla15_pct:.2f}%", f"{sla15_pct - BENCHMARKS_2026['sla_anchor']:+.2f} pts vs 82%")
    c5.metric("Process Capability", f"{sigma_lvl:.2f}σ", f"{dpmo:,} DPMO")

    st.markdown(
        f"""
        <div class="insight-card">
            <strong>Executive Pulse ({len(df):,} filtered interactions):</strong>
            Current CSAT sits at <strong>{csat_pct:.2f}%</strong> ({sigma_lvl:.2f}σ / {dpmo:,} DPMO).
            The sharpest operational cliff occurs past the <strong>15-minute First Response Time (FRT)</strong> threshold,
            making queue pacing and Email backlog triage the highest-leverage levers toward the 88% industry anchor.
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_left, col_right = st.columns(2)

    # 1A. 15-Minute SLA Cliff
    with col_left:
        order_buckets = ["<=2m", "3-5m", "6-15m", "16-60m", "1-24h", ">24h"]
        cliff = (
            df[df["_frt_bucket"].isin(order_buckets)]
            .groupby("_frt_bucket", as_index=False)
            .agg(tickets=("_is_dsat", "size"), csat=("_is_top2", lambda s: s.mean() * 100), dsat=("_is_dsat", lambda s: s.mean() * 100))
        )
        cliff["_frt_bucket"] = pd.Categorical(cliff["_frt_bucket"], categories=order_buckets, ordered=True)
        cliff = cliff.sort_values("_frt_bucket")

        fig_cliff = go.Figure()
        fig_cliff.add_trace(
            go.Bar(
                x=cliff["_frt_bucket"].astype(str),
                y=cliff["csat"],
                name="CSAT %",
                marker_color=[
                    BRAND_PALETTE["positive"] if b in ["<=2m", "3-5m", "6-15m"] else BRAND_PALETTE["accent"]
                    for b in cliff["_frt_bucket"]
                ],
                text=[f"{v:.1f}%" for v in cliff["csat"]],
                textposition="outside",
            )
        )
        fig_cliff.add_trace(
            go.Scatter(
                x=cliff["_frt_bucket"].astype(str),
                y=cliff["dsat"],
                name="DSAT %",
                mode="lines+markers+text",
                line=dict(color=BRAND_PALETTE["plum"], width=3),
                marker=dict(size=8),
                text=[f"{v:.1f}%" for v in cliff["dsat"]],
                textposition="top center",
            )
        )
        fig_cliff.add_hline(y=88.0, line_dash="dot", line_color=BRAND_PALETTE["positive"], annotation_text="2026 Anchor (88%)")
        fig_cliff.update_yaxes(range=[0, 108], title="Percentage (%)")
        st.plotly_chart(apply_brand_theme(fig_cliff, "15-Minute SLA Cliff: CSAT Decay & DSAT Surge by FRT"), use_container_width=True)

    # 1B. Top-10 Pareto DSAT Drivers
    with col_right:
        dsat_only = df[df["_is_dsat"] == 1]
        if not dsat_only.empty:
            pareto = dsat_only["_subcat"].value_counts().reset_index()
            pareto.columns = ["subcat", "dsat_count"]
            pareto["share_pct"] = pareto["dsat_count"] / pareto["dsat_count"].sum() * 100
            pareto["cum_pct"] = pareto["share_pct"].cumsum()
            top10 = pareto.head(10)

            fig_pareto = go.Figure()
            fig_pareto.add_trace(
                go.Bar(
                    x=top10["subcat"],
                    y=top10["share_pct"],
                    name="Share of DSAT %",
                    marker_color=[BRAND_PALETTE["accent"] if i < 4 else BRAND_PALETTE["plum"] for i in range(len(top10))],
                    text=[f"{v:.1f}%" for v in top10["share_pct"]],
                    textposition="outside",
                )
            )
            fig_pareto.add_trace(
                go.Scatter(
                    x=top10["subcat"],
                    y=top10["cum_pct"],
                    name="Cumulative %",
                    yaxis="y2",
                    mode="lines+markers",
                    line=dict(color=BRAND_PALETTE["positive"], width=2.8),
                )
            )
            fig_pareto.update_layout(
                yaxis=dict(title="Share of Total DSAT (%)", range=[0, max(top10["share_pct"].max() * 1.25, 35)]),
                yaxis2=dict(title="Cumulative %", overlaying="y", side="right", range=[0, 108], showgrid=False),
                xaxis_tickangle=-28,
            )
            st.plotly_chart(apply_brand_theme(fig_pareto, "Six Sigma 80/20 Pareto: Top 10 DSAT Sub-Categories"), use_container_width=True)

    # 1C. Channel Sigma Capability & Daily SPC p-Chart
    col_ch, col_spc = st.columns([1, 1.55])
    with col_ch:
        ch_df = (
            df.groupby("_channel", as_index=False)
            .agg(tickets=("_is_dsat", "size"), dsat_rate=("_is_dsat", "mean"), csat=("_is_top2", lambda s: s.mean() * 100))
        )
        ch_df["sigma"] = ch_df["dsat_rate"].apply(lambda r: calc_sigma(r)[0])
        ch_df["dpmo"] = ch_df["dsat_rate"].apply(lambda r: calc_sigma(r)[1])
        ch_df = ch_df.sort_values("sigma", ascending=True)

        fig_ch = go.Figure(
            go.Bar(
                y=ch_df["_channel"],
                x=ch_df["sigma"],
                orientation="h",
                marker_color=[BRAND_PALETTE["negative"] if s < 2.4 else BRAND_PALETTE["plum"] for s in ch_df["sigma"]],
                text=[f"{s:.2f}σ ({d:,} DPMO)" for s, d in zip(ch_df["sigma"], ch_df["dpmo"])],
                textposition="outside",
            )
        )
        fig_ch.add_vline(x=3.0, line_dash="dash", line_color=BRAND_PALETTE["positive"], annotation_text="3.0σ Target")
        fig_ch.update_xaxes(range=[0, 3.6], title="Six Sigma Level (1.5σ Shift)")
        st.plotly_chart(apply_brand_theme(fig_ch, "Channel Six Sigma Capability"), use_container_width=True)

    with col_spc:
        daily = (
            df.dropna(subset=["_date"])
            .groupby("_date", as_index=False)
            .agg(n=("_is_dsat", "size"), dsat=("_is_dsat", "mean"))
            .sort_values("_date")
        )
        daily = daily[daily["n"] >= 50]
        if len(daily) >= 3:
            p_bar = daily["dsat"].mean()
            se = np.sqrt(p_bar * (1 - p_bar) / daily["n"])
            daily["ucl"] = (p_bar + 3 * se) * 100
            daily["lcl"] = np.maximum(0, p_bar - 3 * se) * 100
            daily["dsat_pct"] = daily["dsat"] * 100
            daily["breach"] = np.where(
                daily["dsat_pct"] > daily["ucl"],
                "Upper Breach",
                np.where(daily["dsat_pct"] < daily["lcl"], "Lower Shift", "In Control"),
            )

            fig_spc = go.Figure()
            fig_spc.add_trace(go.Scatter(x=daily["_date"], y=daily["ucl"], name="UCL (+3σ)", line=dict(color=BRAND_PALETTE["negative"], dash="dot", width=1.5)))
            fig_spc.add_trace(go.Scatter(x=daily["_date"], y=daily["lcl"], name="LCL (-3σ)", line=dict(color=BRAND_PALETTE["positive"], dash="dot", width=1.5)))
            fig_spc.add_trace(go.Scatter(x=daily["_date"], y=[p_bar * 100] * len(daily), name=f"Mean ({p_bar*100:.1f}%)", line=dict(color=BRAND_PALETTE["muted"], dash="dash", width=1.2)))
            fig_spc.add_trace(
                go.Scatter(
                    x=daily["_date"],
                    y=daily["dsat_pct"],
                    name="Daily DSAT %",
                    mode="lines+markers",
                    line=dict(color=BRAND_PALETTE["plum"], width=2.4),
                    marker=dict(
                        size=8,
                        color=[
                            BRAND_PALETTE["negative"] if b == "Upper Breach"
                            else BRAND_PALETTE["positive"] if b == "Lower Shift"
                            else BRAND_PALETTE["plum"]
                            for b in daily["breach"]
                        ],
                    ),
                )
            )
            fig_spc.update_yaxes(title="Daily DSAT Rate (%)")
            st.plotly_chart(apply_brand_theme(fig_spc, "Daily Statistical Process Control (SPC p-Chart ±3σ)"), use_container_width=True)


# ------------------------------------------------------------------------------
# TAB 2: LIVE 90-DAY OPERATIONAL IMPACT SIMULATOR (GHOST-BEFORE VS LIVE-AFTER)
# ------------------------------------------------------------------------------
with tab2:
    st.markdown('<div class="section-eyebrow">Interactive Playbook Sandbox</div>', unsafe_allow_html=True)
    st.markdown("Adjust operational levers, WFM shift balancing, automation, coaching, and QA audit budget to watch **Live After** metrics shift inside the **Faded Before** baseline.")

    # Scope selector (independent of sidebar so hiring managers can test any Supervisor team instantly)
    sim_col1, sim_col2, sim_col3, sim_col4 = st.columns([1.4, 1, 1, 1])
    with sim_col1:
        sim_scope = st.selectbox("Simulation Scope (Team)", ["All Operations (85,907/mo)"] + sorted(df_full["_supervisor"].unique().tolist()), key="sim_scope")
    with sim_col2:
        cb_vip = st.checkbox("VIP Fast-Track (≤5m)", value=True)
    with sim_col3:
        cb_email = st.checkbox("Email → Callback SLA", value=True)
    with sim_col4:
        cb_trainee = st.checkbox("Trainee Complex Re-Route", value=True)

    s_col1, s_col2, s_col3 = st.columns(3)
    with s_col1:
        sla_cap = st.slider("Hard SLA Cap (Minutes)", min_value=5, max_value=60, value=15, step=5)
        ops_comp = st.slider("Real-World Ops Compliance (%)", min_value=10, max_value=100, value=75, step=5)
    with s_col2:
        wfm_shift_pct = st.slider("Morning Shift WFM Rebalancing (%)", min_value=0, max_value=50, value=15, step=5)
        cohort4_pct = st.slider("Cohort-4 Coaching Parity (%)", min_value=0, max_value=100, value=50, step=10)
    with s_col3:
        bot_deflect_pct = st.slider("Top-4 Pareto Self-Service Bot (%)", min_value=0, max_value=60, value=20, step=5)
        qa_budget_pct = st.slider("Risk-Based QA Audit Budget (%)", min_value=5, max_value=40, value=20, step=5)

    sim_df = df_full if sim_scope.startswith("All Operations") else df_full[df_full["_supervisor"] == sim_scope].copy()
    n_scope = len(sim_df)
    comp = ops_comp / 100.0

    # Baseline metrics
    base_dsat_prob = sim_df["_is_dsat"].astype(float).values
    base_dsat = float(base_dsat_prob.mean())
    base_csat = float(sim_df["_is_top2"].mean())
    base_sla = float(sim_df["_sla15"].mean())
    base_sigma, base_dpmo = calc_sigma(base_dsat)

    # Vectorized counterfactual risk reduction (grounded in Step 5–7.2 elasticities, zero double counting)
    p = sim_df["_exp_dsat"].clip(0.02, 0.95).values.copy()
    # Scale expected probabilities to match exact scope empirical baseline
    scale_factor = base_dsat / max(p.mean(), 1e-6)
    p = np.clip(p * scale_factor, 0.01, 0.98)

    frt_vals = sim_df["_frt"].fillna(15.0).values
    is_vip = sim_df["_is_vip"].values == 1
    is_email = sim_df["_channel"].values == "Email"
    is_trainee_complex = (sim_df["_is_trainee"].values == 1) & (sim_df["_is_top4"].values == 1)
    is_morning = sim_df["_shift"].values == "Morning"
    is_top4 = sim_df["_is_top4"].values == 1

    sim_p = p.copy()
    sim_sla_flags = sim_df["_sla15"].values.astype(float).copy()

    # 1. VIP Fast-Track (<=5m)
    if cb_vip:
        mask = is_vip & (frt_vals > 5)
        sim_p[mask] *= (1.0 - 0.30 * comp)
        sim_sla_flags[mask] = np.clip(sim_sla_flags[mask] + comp, 0, 1)

    # 2. Email -> Callback SLA
    if cb_email:
        mask = is_email
        sim_p[mask] *= (1.0 - 0.24 * comp)
        sim_sla_flags[mask] = np.clip(sim_sla_flags[mask] + 0.55 * comp, 0, 1)

    # 3. Trainee Complex Re-Route
    if cb_trainee:
        mask = is_trainee_complex
        sim_p[mask] *= (1.0 - 0.22 * comp)

    # 4. Hard SLA Cap
    sla_strength = np.clip((60.0 - sla_cap) / 45.0, 0.0, 1.15)
    mask_sla = frt_vals > sla_cap
    sim_p[mask_sla] *= (1.0 - 0.22 * sla_strength * comp)
    if sla_cap <= 15:
        sim_sla_flags[mask_sla] = np.clip(sim_sla_flags[mask_sla] + comp, 0, 1)

    # 5. Morning Shift WFM Rebalancing
    if wfm_shift_pct > 0:
        sim_p[is_morning] *= (1.0 - 0.14 * (wfm_shift_pct / 100.0) * comp)
        sim_sla_flags[is_morning] = np.clip(sim_sla_flags[is_morning] + 0.20 * (wfm_shift_pct / 100.0), 0, 1)

    # 6. Top-4 Pareto Self-Service Bot Deflection
    bot_deflected_tickets = int(round(is_top4.sum() * (bot_deflect_pct / 100.0)))
    if bot_deflect_pct > 0:
        sim_p[is_top4] *= (1.0 - 0.10 * (bot_deflect_pct / 100.0))

    # 7. Cohort-4 Coaching Parity (bottom 20.4% agent cohort)
    if cohort4_pct > 0:
        dsat_reduction_coach = 0.0051 * (cohort4_pct / 50.0)
        sim_p = np.clip(sim_p - dsat_reduction_coach, 0.01, 0.98)

    new_dsat = float(sim_p.mean())
    dsat_drop = max(0.0, base_dsat - new_dsat)
    new_csat = min(0.99, base_csat + dsat_drop)
    new_sla = float(sim_sla_flags.mean())
    prevented_mo = int(round(dsat_drop * n_scope))
    new_sigma, new_dpmo = calc_sigma(new_dsat)

    # KPI Row
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Projected CSAT %", f"{new_csat*100:.2f}%", f"+{dsat_drop*100:.2f} pts")
    k2.metric("DSATs Prevented / Mo", f"{prevented_mo:,}", f"-{dsat_drop*100:.2f} pts DSAT")
    k3.metric("Bot Deflected / Mo", f"{bot_deflected_tickets:,}", f"{bot_deflect_pct}% Top-4 Pareto")
    k4.metric("Projected Sigma Level", f"{new_sigma:.2f}σ", f"+{new_sigma - base_sigma:.2f}σ ({new_dpmo:,} DPMO)")

    # 3-Panel Ghost-Before vs Live-After Charts
    g1, g2, g3 = st.columns([1.05, 1.15, 0.95])

    with g1:
        metrics_x = ["CSAT %", "SLA ≤15m %", "DSAT %"]
        before_y = [base_csat * 100, base_sla * 100, base_dsat * 100]
        after_y = [new_csat * 100, new_sla * 100, new_dsat * 100]

        fig_g1 = go.Figure()
        fig_g1.add_trace(
            go.Bar(
                x=metrics_x,
                y=before_y,
                name="Before (Baseline)",
                width=0.68,
                marker=dict(color=BRAND_PALETTE["ghost"], line=dict(color=BRAND_PALETTE["ghost_line"], width=1.5)),
            )
        )
        fig_g1.add_trace(
            go.Bar(
                x=metrics_x,
                y=after_y,
                name="After (Live)",
                width=0.42,
                marker_color=[BRAND_PALETTE["positive"], BRAND_PALETTE["plum"], BRAND_PALETTE["accent"]],
                text=[f"{a:.1f}%<br>({a-b:+.1f}p)" for a, b in zip(after_y, before_y)],
                textposition="outside",
            )
        )
        fig_g1.add_hline(y=88.0, line_dash="dot", line_color=BRAND_PALETTE["positive"])
        fig_g1.update_layout(barmode="overlay", yaxis=dict(range=[0, 112], title="Percentage (%)"))
        st.plotly_chart(apply_brand_theme(fig_g1, "A. Core KPIs: Faded Before vs. Live After", height=400), use_container_width=True)

    with g2:
        ch_rows = [{"Channel": "Overall", "Before": base_dsat * 100, "After": new_dsat * 100}]
        for ch_name in ["Outcall", "Inbound", "Email"]:
            m = sim_df["_channel"].values == ch_name
            if m.sum() > 0:
                ch_rows.append({"Channel": ch_name, "Before": float(p[m].mean() * 100), "After": float(sim_p[m].mean() * 100)})
        ch_sim = pd.DataFrame(ch_rows)

        fig_g2 = go.Figure()
        fig_g2.add_trace(
            go.Bar(
                y=ch_sim["Channel"],
                x=ch_sim["Before"],
                name="Before DSAT %",
                orientation="h",
                width=0.68,
                marker=dict(color="#F9D6E5", line=dict(color=BRAND_PALETTE["accent"], width=1)),
            )
        )
        fig_g2.add_trace(
            go.Bar(
                y=ch_sim["Channel"],
                x=ch_sim["After"],
                name="After DSAT %",
                orientation="h",
                width=0.40,
                marker_color=BRAND_PALETTE["positive"],
                text=[f"{b:.1f}% → {a:.1f}% ({a-b:+.1f}p)" for b, a in zip(ch_sim["Before"], ch_sim["After"])],
                textposition="outside",
            )
        )
        fig_g2.update_layout(barmode="overlay", xaxis=dict(range=[0, max(ch_sim["Before"].max() * 1.55, 28)], title="DSAT Rate (%)"))
        st.plotly_chart(apply_brand_theme(fig_g2, "B. Channel DSAT % Inside Faded Baseline", height=400), use_container_width=True)

    with g3:
        # Interpolate verified Step 6.1 QA+NLP Lift curve (10%->37.6%, 20%->55.0%, 30%->68.0%, 50%->83.9%)
        xp = np.array([0, 10, 20, 30, 50, 100])
        yp = np.array([0, 37.59, 55.01, 68.00, 83.94, 100.0])
        ml_capture_pct = float(np.interp(qa_budget_pct, xp, yp))
        lift_x = ml_capture_pct / qa_budget_pct

        remaining_dsats = max(1, int(round(new_dsat * n_scope)))
        rand_caught = int(round(remaining_dsats * (qa_budget_pct / 100.0)))
        ml_caught = int(round(remaining_dsats * (ml_capture_pct / 100.0)))

        fig_g3 = go.Figure(
            go.Bar(
                x=["Random QA", f"Risk-Ranked QA<br>({lift_x:.2f}× Lift)"],
                y=[rand_caught, ml_caught],
                width=0.48,
                marker_color=[BRAND_PALETTE["ghost_line"], BRAND_PALETTE["accent"]],
                text=[f"{rand_caught:,}<br>({qa_budget_pct:.0f}%)", f"{ml_caught:,}<br>({ml_capture_pct:.1f}%)"],
                textposition="outside",
            )
        )
        fig_g3.update_yaxes(range=[0, max(ml_caught * 1.28, 10)], title="Monthly DSATs Caught")
        st.plotly_chart(apply_brand_theme(fig_g3, f"C. QA Defect Capture @ {qa_budget_pct}% Budget", height=400), use_container_width=True)


# ------------------------------------------------------------------------------
# TAB 3: FAIR CASE-MIX SCORECARDS & AGENT COACHING PERSONAS
# ------------------------------------------------------------------------------
with tab3:
    sup_df = (
        df.groupby("_supervisor", as_index=False)
        .agg(
            tickets=("_is_dsat", "size"),
            csat_pct=("_is_top2", lambda s: s.mean() * 100),
            actual_dsat_pct=("_is_dsat", lambda s: s.mean() * 100),
            exp_dsat_pct=("_exp_dsat", lambda s: s.mean() * 100),
            sla15_pct=("_sla15", lambda s: s.mean() * 100),
        )
    )
    sup_df["fair_delta_pts"] = sup_df["exp_dsat_pct"] - sup_df["actual_dsat_pct"]
    sup_df = sup_df.sort_values("fair_delta_pts", ascending=False)

    col_s1, col_s2 = st.columns([1.2, 1])
    with col_s1:
        top_bot = pd.concat([sup_df.head(8), sup_df.tail(8)]).drop_duplicates().sort_values("fair_delta_pts")
        fig_sup = go.Figure(
            go.Bar(
                y=top_bot["_supervisor"],
                x=top_bot["fair_delta_pts"],
                orientation="h",
                marker_color=[BRAND_PALETTE["positive"] if v >= 0 else BRAND_PALETTE["negative"] for v in top_bot["fair_delta_pts"]],
                text=[f"{v:+.2f} pts" for v in top_bot["fair_delta_pts"]],
                textposition="outside",
            )
        )
        fig_sup.add_vline(x=0, line_color=BRAND_PALETTE["charcoal"], line_width=1.2)
        fig_sup.update_xaxes(title="Fair Delta (Expected − Actual DSAT pts | Higher = Better)")
        st.plotly_chart(apply_brand_theme(fig_sup, "Supervisor Fair Case-Mix Scorecard (Hidden Stars vs. Priority Coaching)", height=460), use_container_width=True)

    with col_s2:
        st.markdown('<div class="section-eyebrow">Full Supervisor Ledger</div>', unsafe_allow_html=True)
        disp_sup = sup_df.rename(
            columns={
                "_supervisor": "Supervisor",
                "tickets": "Tickets",
                "csat_pct": "CSAT %",
                "actual_dsat_pct": "Actual DSAT %",
                "exp_dsat_pct": "Expected DSAT %",
                "fair_delta_pts": "Fair Delta (pts)",
                "sla15_pct": "SLA ≤15m %",
            }
        )
        st.dataframe(
            disp_sup.style.format(
                {
                    "Tickets": "{:,}",
                    "CSAT %": "{:.2f}%",
                    "Actual DSAT %": "{:.2f}%",
                    "Expected DSAT %": "{:.2f}%",
                    "Fair Delta (pts)": "{:+.2f}",
                    "SLA ≤15m %": "{:.1f}%",
                }
            ),
            use_container_width=True,
            height=410,
        )

    st.markdown("---")
    personas_df = build_agent_personas(df_full)
    if not personas_df.empty and "persona" in personas_df.columns:
        p1, p2 = st.columns([1.1, 1.1])
        persona_colors = {
            "1. Elite Floor Stars": BRAND_PALETTE["positive"],
            "2. Fast Steady Core": BRAND_PALETTE["plum"],
            "3. Speed/Queue-Strained": BRAND_PALETTE["warning"],
            "4. Priority Coaching Cohort": BRAND_PALETTE["negative"],
        }
        with p1:
            fig_pca = px.scatter(
                personas_df,
                x="pc1",
                y="pc2",
                color="persona",
                color_discrete_map=persona_colors,
                hover_data=["_agent", "supervisor", "tickets", "csat_pct", "fair_delta_pts"],
                opacity=0.82,
            )
            fig_pca.update_xaxes(title="PC1 — Quality & Fair Lift Axis")
            fig_pca.update_yaxes(title="PC2 — Speed & Workload Axis")
            st.plotly_chart(apply_brand_theme(fig_pca, f"K-Means Agent Coaching Personas (n = {len(personas_df):,} Agents ≥50 Tickets)", height=410), use_container_width=True)

        with p2:
            p_sum = (
                personas_df.groupby("persona", as_index=False)
                .agg(
                    Agents=("_agent", "size"),
                    Avg_Tickets=("tickets", "mean"),
                    CSAT=("csat_pct", "mean"),
                    FCR=("fcr_pct", "mean"),
                    SLA15=("sla15_pct", "mean"),
                    Fair_Delta=("fair_delta_pts", "mean"),
                    Email_Pct=("email_pct", "mean"),
                )
                .sort_values("persona")
            )
            heat_cols = ["CSAT", "FCR", "SLA15", "Fair_Delta", "Avg_Tickets", "Email_Pct"]
            z_norm = (p_sum[heat_cols] - p_sum[heat_cols].mean()) / p_sum[heat_cols].std().replace(0, 1)
            z_norm["Email_Pct"] = -z_norm["Email_Pct"]  # lower email share is easier

            text_vals = [
                [
                    f"{row['CSAT']:.1f}%",
                    f"{row['FCR']:.1f}%",
                    f"{row['SLA15']:.1f}%",
                    f"{row['Fair_Delta']:+.2f}p",
                    f"{row['Avg_Tickets']:.0f}",
                    f"{row['Email_Pct']:.1f}%",
                ]
                for _, row in p_sum.iterrows()
            ]
            fig_hm = go.Figure(
                go.Heatmap(
                    z=z_norm.values,
                    x=["CSAT %", "FCR %", "SLA ≤15m", "Fair Delta", "Avg Tickets", "Email %"],
                    y=[f"{r['persona']} (n={r['Agents']})" for _, r in p_sum.iterrows()],
                    text=text_vals,
                    texttemplate="%{text}",
                    colorscale=[[0.0, "#D90452"], [0.5, "#FAF8FC"], [1.0, "#00A878"]],
                    showscale=False,
                )
            )
            fig_hm.update_yaxes(autorange="reversed")
            st.plotly_chart(apply_brand_theme(fig_hm, "Agent Persona KPI Blueprint (Relative Z-Score Coloring)", height=410), use_container_width=True)


# ------------------------------------------------------------------------------
# TAB 4: QA TEXT ANALYTICS & ROOT-CAUSE OWNERSHIP
# ------------------------------------------------------------------------------
with tab4:
    remarks_df = df[df["_has_remark"]].copy()
    has_vader = remarks_df["_vader"].notna().any()

    if has_vader:
        v_band = np.where(
            ~df["_has_remark"],
            "No Remark",
            np.where(df["_vader"] <= -0.05, "Negative (≤ -0.05)", np.where(df["_vader"] >= 0.05, "Positive (≥ +0.05)", "Neutral")),
        )
        df["_vader_band"] = v_band

        hidden_dissat = int(((df["_has_remark"]) & (df["_is_top2"] == 1) & (df["_vader"] <= -0.30)).sum())
        polite_dsat = int(((df["_has_remark"]) & (df["_is_dsat"] == 1) & (df["_vader"] >= 0.30)).sum())

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Remarks Analyzed", f"{len(remarks_df):,}", f"{len(remarks_df)/len(df)*100:.1f}% of tickets")
        m2.metric("Negative Remark DSAT", f"{df.loc[df['_vader_band']=='Negative (≤ -0.05)', '_is_dsat'].mean()*100:.1f}%", "Highest QA triage signal")
        m3.metric("Hidden Dissatisfaction", f"{hidden_dissat:,}", "CSAT 4–5 but VADER ≤ -0.30")
        m4.metric("Polite DSAT Alerts", f"{polite_dsat:,}", "DSAT 1–2 but VADER ≥ +0.30")

        q1, q2 = st.columns(2)
        with q1:
            vb = (
                df.groupby("_vader_band", as_index=False)
                .agg(tickets=("_is_dsat", "size"), dsat_pct=("_is_dsat", lambda s: s.mean() * 100))
                .sort_values("dsat_pct", ascending=False)
            )
            fig_vb = go.Figure(
                go.Bar(
                    x=vb["_vader_band"],
                    y=vb["dsat_pct"],
                    marker_color=[
                        BRAND_PALETTE["negative"] if "Negative" in b
                        else BRAND_PALETTE["warning"] if "Neutral" in b
                        else BRAND_PALETTE["positive"] if "Positive" in b
                        else BRAND_PALETTE["ghost_line"]
                        for b in vb["_vader_band"]
                    ],
                    text=[f"{v:.1f}% (n={n:,})" for v, n in zip(vb["dsat_pct"], vb["tickets"])],
                    textposition="outside",
                )
            )
            fig_vb.update_yaxes(range=[0, max(vb["dsat_pct"].max() * 1.25, 70)], title="DSAT Rate (%)")
            st.plotly_chart(apply_brand_theme(fig_vb, "VADER Sentiment Band vs. Actual DSAT Rate"), use_container_width=True)

        with q2:
            # Ownership split on DSAT remarks (uses Step 4.2 column if present, else keyword taxonomy)
            col_own = pick_col(df, ["dsat_ownership", "ownership_bucket", "root_cause_ownership"])
            dsat_rem = df[(df["_is_dsat"] == 1) & (df["_has_remark"])].copy()
            if col_own is not None:
                own_counts = dsat_rem[col_own].value_counts().reset_index()
                own_counts.columns = ["Owner", "Count"]
            else:
                txt = dsat_rem["_remark"].str.lower()
                is_agent = txt.str.contains(r"rude|behaviour|behavior|disconnect|hang up|listen|agent|executive|unprofessional|not resolved|no resolution", regex=True)
                is_proc = txt.str.contains(r"refund|delivery|delay|late|pickup|return|replace|product|damaged|broken|policy|courier|cancel", regex=True)
                own = np.where(is_agent & is_proc, "Both (Agent + Process)", np.where(is_proc, "Process / Policy / Vendor", np.where(is_agent, "Agent-Controllable", "Generic / Unspecified")))
                own_counts = pd.Series(own).value_counts().reset_index()
                own_counts.columns = ["Owner", "Count"]

            fig_own = px.pie(
                own_counts,
                names="Owner",
                values="Count",
                hole=0.52,
                color_discrete_sequence=[BRAND_PALETTE["plum"], BRAND_PALETTE["accent"], BRAND_PALETTE["warning"], BRAND_PALETTE["ghost_line"]],
            )
            fig_own.update_traces(textinfo="percent+label", textposition="outside")
            st.plotly_chart(apply_brand_theme(fig_own, "DSAT Root-Cause Ownership Split (Remarks Only)"), use_container_width=True)
    else:
        st.info("VADER sentiment scores were not found in the loaded parquet file. Run Step 4.1 in the notebook to unlock full QA NLP analytics.")


# ------------------------------------------------------------------------------
# TAB 5: LIVE SINGLE-TICKET DSAT RISK CALCULATOR (GAUGE)
# ------------------------------------------------------------------------------
with tab5:
    st.markdown('<div class="section-eyebrow">Real-Time Triage &amp; Escalation Assistant</div>', unsafe_allow_html=True)
    st.markdown("Configure a live customer interaction to estimate **DSAT Risk Probability** and surface the recommended **Supervisor / QA Action Playbook**.")

    in_col, out_col = st.columns([1.1, 1.2])
    with in_col:
        t_chan = st.selectbox("Channel", sorted(df_full["_channel"].unique().tolist()), key="calc_ch")
        t_shift = st.selectbox("Shift", sorted(df_full["_shift"].unique().tolist()), key="calc_sh")
        t_tenure = st.selectbox("Agent Tenure", sorted(df_full["_tenure"].unique().tolist()), key="calc_ten")
        t_subcat = st.selectbox("Sub-Category", sorted(df_full["_subcat"].unique().tolist()), key="calc_sub")
        t_frt = st.slider("First Response Time (Minutes)", 0, 1440, 12, step=1)
        t_price = st.number_input("Item Price (INR)", min_value=0, max_value=200000, value=1500, step=250)
        t_sent = st.select_slider("Customer Remark Tone (Optional)", options=["No Remark", "Positive", "Neutral", "Negative"], value="No Remark")

    # Empirical + calibrated multi-factor DSAT risk estimator (grounded in dataset rates)
    base_r = df_full["_is_dsat"].mean()
    ch_mult = df_full.loc[df_full["_channel"] == t_chan, "_is_dsat"].mean() / base_r
    sh_mult = df_full.loc[df_full["_shift"] == t_shift, "_is_dsat"].mean() / base_r
    ten_mult = df_full.loc[df_full["_tenure"] == t_tenure, "_is_dsat"].mean() / base_r
    sub_mult = df_full.loc[df_full["_subcat"] == t_subcat, "_is_dsat"].mean() / base_r

    if t_frt <= 2:
        frt_mult = 0.65
    elif t_frt <= 5:
        frt_mult = 0.78
    elif t_frt <= 15:
        frt_mult = 1.00
    elif t_frt <= 60:
        frt_mult = 1.48
    elif t_frt <= 720:
        frt_mult = 2.05
    else:
        frt_mult = 2.65

    vip_mult = 1.38 if t_price > 5000 else 1.00
    sent_mult = {"No Remark": 1.00, "Positive": 0.52, "Neutral": 1.75, "Negative": 3.45}[t_sent]

    odds = (base_r / (1 - base_r)) * ch_mult * sh_mult * ten_mult * sub_mult * frt_mult * vip_mult * sent_mult
    risk_prob = float(np.clip(odds / (1 + odds), 0.01, 0.98)) * 100

    with out_col:
        gauge_color = (
            BRAND_PALETTE["positive"] if risk_prob < 20
            else BRAND_PALETTE["warning"] if risk_prob < 45
            else BRAND_PALETTE["negative"]
        )
        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=risk_prob,
                number={"suffix": "%", "font": {"size": 46, "color": BRAND_PALETTE["charcoal"]}},
                title={"text": "Predicted DSAT Risk Probability", "font": {"size": 16, "color": BRAND_PALETTE["plum"]}},
                gauge={
                    "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": BRAND_PALETTE["muted"]},
                    "bar": {"color": gauge_color},
                    "bgcolor": "#FAF8FC",
                    "borderwidth": 1,
                    "bordercolor": BRAND_PALETTE["grid"],
                    "steps": [
                        {"range": [0, 20], "color": "#E6F7F1"},
                        {"range": [20, 45], "color": "#FEF3C7"},
                        {"range": [45, 100], "color": "#FCE4EE"},
                    ],
                    "threshold": {"line": {"color": BRAND_PALETTE["plum_dark"], "width": 3}, "thickness": 0.8, "value": 45},
                },
            )
        )
        st.plotly_chart(apply_brand_theme(fig_gauge, height=340), use_container_width=True)

        actions = []
        if t_frt > 15:
            actions.append("**SLA Breach Recovery:** Trigger immediate proactive callback or senior floor escalation (past 15-min cliff).")
        if t_chan == "Email":
            actions.append("**Email Queue Triage:** Convert delayed email thread into an outbound resolution call.")
        if t_price > 5000:
            actions.append("**VIP Fast-Track:** Route to Tier-2 / Elite Floor Stars cohort (high item value >5,000 INR).")
        if "On Job Training" in t_tenure or "0-30" in t_tenure:
            actions.append("**Trainee Guardrail:** Pair with floor mentor or side-by-side live whisper before closing.")
        if t_sent == "Negative":
            actions.append("**Priority QA Audit:** Flag automatically for Top-20% Risk-Ranked QA review (2.75× capture lift).")
        if not actions:
            actions.append("**Standard Cadence:** Ticket sits in low-risk band; maintain standard FCR verification checklist.")

        band_label = "LOW RISK" if risk_prob < 20 else "WATCH / COACHING" if risk_prob < 45 else "CRITICAL ESCALATION"
        st.markdown(
            f"""
            <div class="insight-card">
                <strong>Recommended Action Playbook — {band_label} ({risk_prob:.1f}% DSAT Risk):</strong><br/>
                {"<br/>".join("• " + a for a in actions)}
            </div>
            """,
            unsafe_allow_html=True,
        )