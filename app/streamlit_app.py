import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go

# ---- Page Config ----
st.set_page_config(page_title="Rossmann Sales Forecast", layout="wide", page_icon="📦")

# ---- Custom CSS — "Inventory Ledger" theme ----
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F5F6F3;
}

#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; }

/* ---- Hero Header ---- */
.ledger-header {
    padding: 1.8rem 2rem;
    background: #14213D;
    border-radius: 10px;
    margin-bottom: 1.6rem;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 1rem;
}
.ledger-tag {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #7DD8D3;
    background: rgba(125,216,211,0.12);
    padding: 4px 10px;
    border-radius: 3px;
    display: inline-block;
    margin-bottom: 0.7rem;
}
.ledger-title {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 2.2rem;
    color: #F5F6F3;
    letter-spacing: -0.02em;
    margin-bottom: 0.3rem;
}
.ledger-subtitle {
    font-family: 'Inter', sans-serif;
    font-size: 0.95rem;
    color: #AEB6C4;
    max-width: 560px;
    line-height: 1.5;
}
.stack-badges { margin-top: 0.9rem; }
.stack-badge {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    color: #AEB6C4;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    padding: 3px 9px;
    border-radius: 12px;
    margin-right: 6px;
    display: inline-block;
    margin-bottom: 4px;
}
.headline-stat {
    text-align: right;
    border-left: 1px solid rgba(255,255,255,0.15);
    padding-left: 1.5rem;
    min-width: 160px;
}
.headline-stat-value {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 2rem;
    font-weight: 600;
    color: #7DD8D3;
    line-height: 1;
}
.headline-stat-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    color: #AEB6C4;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-top: 0.3rem;
}

/* ---- KPI Cards ---- */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #D8DBD3;
    border-left: 3px solid #0D7377;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 14px rgba(20,33,61,0.08);
}
.kpi-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #5A6072;
    margin-bottom: 0.35rem;
}
.kpi-value {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.75rem;
    font-weight: 600;
    color: #14213D;
}
.kpi-foot {
    font-family: 'Inter', sans-serif;
    font-size: 0.72rem;
    color: #8A9099;
    margin-top: 0.25rem;
}

/* ---- Section labels ---- */
.section-label {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1.15rem;
    color: #14213D;
    margin: 1.8rem 0 0.8rem 0;
    padding-bottom: 0.4rem;
    border-bottom: 1px solid #D8DBD3;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ---- Insight callout ---- */
.insight-box {
    background: #FFF8EF;
    border: 1px solid #F0DDB8;
    border-left: 3px solid #E08E45;
    border-radius: 8px;
    padding: 0.9rem 1.2rem;
    font-family: 'Inter', sans-serif;
    font-size: 0.88rem;
    color: #5A4226;
    margin-bottom: 1rem;
}

/* ---- Sidebar ---- */
section[data-testid="stSidebar"] {
    background-color: #14213D;
}
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #F5F6F3 !important;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border-radius: 4px;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] * {
    color: #14213D !important;
}
section[data-testid="stSidebar"] .stDateInput input,
section[data-testid="stSidebar"] input[type="text"] {
    color: #14213D !important;
    background-color: #FFFFFF !important;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stDateInput label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* ---- Dataframe + table ---- */
[data-testid="stDataFrame"] {
    font-family: 'IBM Plex Mono', monospace;
}
.stTable table { font-family: 'IBM Plex Mono', monospace; font-size: 0.85rem; }

/* ---- Expander ---- */
.streamlit-expanderHeader {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    color: #14213D !important;
}

/* ---- Footer ---- */
.ledger-footer {
    margin-top: 2.5rem;
    padding-top: 1.2rem;
    border-top: 1px solid #D8DBD3;
    font-family: 'Inter', sans-serif;
    font-size: 0.82rem;
    color: #8A9099;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
}
.ledger-footer a {
    color: #0D7377;
    text-decoration: none;
    font-weight: 500;
}
.ledger-footer a:hover { text-decoration: underline; }
</style>
""", unsafe_allow_html=True)

# ---- Hero Header ----
st.markdown("""
<div class="ledger-header">
    <div>
        <span class="ledger-tag">Forecasting Model · LightGBM</span>
        <div class="ledger-title">Rossmann Sales Forecast</div>
        <div class="ledger-subtitle">
            Daily demand forecasting across 1,000+ retail stores — comparing naive,
            classical, and machine learning approaches, validated with time-based
            walk-forward cross-validation.
        </div>
        <div class="stack-badges">
            <span class="stack-badge">Python</span>
            <span class="stack-badge">LightGBM</span>
            <span class="stack-badge">Statsmodels</span>
            <span class="stack-badge">Pandas</span>
            <span class="stack-badge">Streamlit</span>
        </div>
    </div>
    <div class="headline-stat">
        <div class="headline-stat-value">67.6%</div>
        <div class="headline-stat-label">Error Reduction<br>vs. Baseline</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- Approach Expander (for non-technical reviewers) ----
with st.expander("📋  How this model works — methodology summary"):
    st.markdown("""
**Problem:** Predict daily store sales to reduce overstock and stockout costs across Rossmann's retail network.

**Approach:**
1. Engineered lag features (7/14-day sales), rolling averages, and calendar/promo signals from 3 years of historical data.
2. Compared three models: a naive baseline, classical Holt-Winters exponential smoothing, and LightGBM (gradient-boosted trees).
3. Validated using **time-based splits and walk-forward cross-validation** — critical for time series, since random splits leak future information into training.

**Result:** LightGBM cut forecast error (RMSPE) from 48.9% (naive) to 15.9%, with stable performance across 3 rolling validation folds (18.0% ± 1.4%).
    """)

# ---- Load Data & Model ----
@st.cache_data
def load_data():
    return pd.read_csv(
        r'C:\Users\Ramesh Darshanala\rossmann-sales-forecasting\data\processed\test_set.csv',
        parse_dates=['Date']
    )

@st.cache_resource
def load_model():
    return joblib.load(
        r'C:\Users\Ramesh Darshanala\rossmann-sales-forecasting\models\rossmann_lgb_model.pkl'
    )

test_set = load_data()
model = load_model()

features = [
    'Store', 'DayOfWeek', 'Promo', 'SchoolHoliday', 'CompetitionDistance',
    'Promo2', 'Month', 'Day', 'WeekOfYear', 'IsWeekend',
    'Sales_Lag_7', 'Sales_Lag_14', 'Sales_RollingMean_7', 'Sales_RollingMean_30'
]

def rmspe(y_true, y_pred):
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    mask = y_true != 0
    return np.sqrt(np.mean(((y_true[mask] - y_pred[mask]) / y_true[mask]) ** 2))

def mape(y_true, y_pred):
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    mask = y_true != 0
    return np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100

# ---- Sidebar ----
st.sidebar.markdown("### 📦 Filters")
store_list = sorted(test_set['Store'].unique())
selected_store = st.sidebar.selectbox("Select Store", store_list)

date_min = test_set['Date'].min()
date_max = test_set['Date'].max()
date_range = st.sidebar.date_input(
    "Date Range", value=(date_min, date_max), min_value=date_min, max_value=date_max
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
<span style="font-family:'IBM Plex Mono',monospace; font-size:0.75rem; color:#9FB4C7;">
MODEL · LightGBM<br>VALIDATION · Walk-forward CV<br>AVG RMSPE · 18.0% ± 1.4%<br>STORES · 1,115
</span>
""", unsafe_allow_html=True)

# ---- Filter Data ----
store_data = test_set[test_set['Store'] == selected_store].copy()
if len(date_range) == 2:
    start_date, end_date = date_range
    store_data = store_data[
        (store_data['Date'] >= pd.Timestamp(start_date)) &
        (store_data['Date'] <= pd.Timestamp(end_date))
    ]
store_data = store_data.sort_values('Date')

if len(store_data) == 0:
    st.warning("No data available for this store/date range.")
else:
    store_data['Predicted'] = model.predict(store_data[features])
    store_rmspe = rmspe(store_data['Sales'], store_data['Predicted'])
    store_mape = mape(store_data['Sales'], store_data['Predicted'])
    avg_sales = store_data['Sales'].mean()
    promo_days = int(store_data['Promo'].sum())
    total_days = len(store_data)

    # ---- KPI Cards ----
    c1, c2, c3, c4 = st.columns(4)
    kpi_data = [
        ("Avg Daily Sales", f"${avg_sales:,.0f}", f"across {total_days} days"),
        ("Forecast RMSPE", f"{store_rmspe*100:.1f}%", "vs. 48.9% naive baseline"),
        ("Forecast MAPE", f"{store_mape:.1f}%", "mean absolute % error"),
        ("Promo Days", f"{promo_days}", f"of {total_days} days shown"),
    ]
    for col, (label, value, foot) in zip([c1, c2, c3, c4], kpi_data):
        col.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-foot">{foot}</div>
        </div>
        """, unsafe_allow_html=True)

    # ---- Chart ----
    st.markdown(f'<div class="section-label">📈 Store {selected_store} — Actual vs. Predicted</div>', unsafe_allow_html=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=store_data['Date'], y=store_data['Sales'], name='Actual',
        line=dict(color='#0D7377', width=2.5), mode='lines+markers', marker=dict(size=5),
        hovertemplate='%{x|%b %d, %Y}<br>Actual: $%{y:,.0f}<extra></extra>'
    ))
    fig.add_trace(go.Scatter(
        x=store_data['Date'], y=store_data['Predicted'], name='Predicted',
        line=dict(color='#E08E45', width=2.5, dash='dot'), mode='lines+markers', marker=dict(size=5, symbol='x'),
        hovertemplate='%{x|%b %d, %Y}<br>Predicted: $%{y:,.0f}<extra></extra>'
    ))
    fig.update_layout(
        plot_bgcolor='white', paper_bgcolor='white',
        font=dict(family='IBM Plex Mono', color='#14213D', size=12),
        xaxis=dict(showgrid=False, linecolor='#D8DBD3'),
        yaxis=dict(showgrid=True, gridcolor='#EFEFEA', linecolor='#D8DBD3', title='Sales ($)'),
        legend=dict(orientation='h', y=1.12, x=0),
        margin=dict(l=10, r=10, t=10, b=10),
        height=420,
        hovermode='x unified'
    )
    st.plotly_chart(fig, use_container_width=True)

    # ---- Insight callout ----
    diff_pct = ((store_data['Predicted'].sum() - store_data['Sales'].sum()) / store_data['Sales'].sum()) * 100
    direction = "over-forecasts" if diff_pct > 0 else "under-forecasts"
    st.markdown(f"""
    <div class="insight-box">
        💡 <b>Insight:</b> For Store {selected_store} over this period, the model {direction} total sales
        by {abs(diff_pct):.1f}%, with a per-day forecast error (MAPE) of {store_mape:.1f}%.
    </div>
    """, unsafe_allow_html=True)

    # ---- Data Table ----
    st.markdown('<div class="section-label">🧾 Detailed Records</div>', unsafe_allow_html=True)
    display = store_data[['Date', 'Sales', 'Predicted', 'Promo', 'SchoolHoliday']].copy()
    display['Sales'] = display['Sales'].round(0).astype(int)
    display['Predicted'] = display['Predicted'].round(0).astype(int)
    display['Promo'] = display['Promo'].map({1: '🟢 Active', 0: '— None'})
    display['SchoolHoliday'] = display['SchoolHoliday'].map({1: '🟢 Yes', 0: '— No'})
    st.dataframe(display.reset_index(drop=True), use_container_width=True, height=300)

# ---- Model Comparison Footer Section ----
st.markdown('<div class="section-label">🏆 Model Performance — All Stores, Test Period</div>', unsafe_allow_html=True)

summary_df = pd.DataFrame({
    'Model': ['Naive Baseline', 'Holt-Winters', 'LightGBM'],
    'RMSPE (%)': [48.9, 34.3, 15.9],
    'MAPE (%)': [37.6, None, 10.7]
})
st.table(summary_df.style.format({'RMSPE (%)': '{:.1f}', 'MAPE (%)': '{:.1f}'}, na_rep='—'))

st.markdown("""
<div style="font-family:'Inter',sans-serif; font-size:0.9rem; color:#5A6072; margin-top:0.5rem;">
LightGBM reduces forecasting error by <b>67.6%</b> vs. naive baseline, validated using
time-based walk-forward cross-validation (avg RMSPE: 18.0% ± 1.4% across 3 folds).
Lower forecast error reduces both overstock and stockout costs across Rossmann's 1,000+ stores.
</div>
""", unsafe_allow_html=True)

# ---- Footer with links (fill in your details) ----
st.markdown("""
<div class="ledger-footer">
    <span>Built by <b>Nikhita Darshanala</b> · Data Science Project</span>
    <span>
        <a href="https://github.com/nikhita01/rossmann-sales-forecasting" target="_blank">GitHub Repo</a>
        &nbsp;·&nbsp;
        <a href="https://www.linkedin.com/in/nikhita01" target="_blank">LinkedIn</a>
    </span>
</div>
""", unsafe_allow_html=True)