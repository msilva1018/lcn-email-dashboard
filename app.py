
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Email Campaign Dashboard", layout="wide", page_icon="📧")

# ---- Custom CSS ----
st.markdown("""
<style>
    .main { background-color: #f4f6fb; }
    .block-container { padding-top: 1.5rem; padding-bottom: 1rem; }
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 20px 24px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.07);
        text-align: left;
    }
    .metric-label { font-size: 13px; color: #6b7280; font-weight: 500; margin-bottom: 4px; }
    .metric-value { font-size: 32px; font-weight: 700; color: #1e3a5f; margin-bottom: 2px; }
    .metric-up { color: #16a34a; font-size: 13px; font-weight: 500; }
    .metric-down { color: #dc2626; font-size: 13px; font-weight: 500; }
    .section-header { font-size: 18px; font-weight: 700; color: #1e3a5f; margin-bottom: 0.5rem; }
    [data-testid="stSidebar"] { background-color: #1e3a5f; }
    [data-testid="stSidebar"] * { color: white !important; }
    .stDataFrame { border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# ---- Sidebar ----
with st.sidebar:
    st.image("https://via.placeholder.com/180x60/1e3a5f/ffffff?text=LCN+Consulting", use_column_width=True)
    st.markdown("---")
    st.markdown("### 📊 Navigation")
    page = st.radio("", ["Dashboard", "Campaigns", "Contacts", "Performance", "Settings"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown("### ⚙️ Filters")
    date_range = st.selectbox("Date Range", ["Last 7 days", "Last 30 days", "Last 90 days", "Custom"])
    if date_range == "Custom":
        start = st.date_input("Start date", value=date(2026, 4, 1))
        end = st.date_input("End date", value=date(2026, 5, 7))
    st.markdown("---")
    st.success("🟢 HubSpot Connected")

# ---- Sample Data ----
perf_data = pd.DataFrame({
    "Date": ["Apr 8", "Apr 15", "Apr 22", "Apr 29", "May 6"],
    "Opens": [39.2, 41.0, 40.3, 44.1, 42.6],
    "Clicks": [16.1, 17.8, 17.2, 20.5, 18.3]
})

campaigns_df = pd.DataFrame({
    "Campaign Name": [
        "Q2 Market Intelligence Report",
        "Pharma CI Trends Newsletter",
        "Webinar Invitation: CI Best Practices",
        "New Service Announcement",
        "Monthly Digest – April",
        "Product Update: New Features"
    ],
    "Sent": [2450, 3120, 1890, 2100, 2750, 1540],
    "Delivered (%)": [98.7, 99.1, 97.8, 98.2, 99.0, 97.5],
    "Opened (%)": [52.3, 48.7, 45.2, 41.8, 38.4, 35.1],
    "Clicked (%)": [24.1, 21.5, 19.8, 17.2, 15.9, 14.3],
    "Date": ["May 5, 2026", "May 1, 2026", "Apr 28, 2026", "Apr 22, 2026", "Apr 15, 2026", "Apr 8, 2026"]
})

# ---- KPI Metrics ----
st.markdown("## 📧 Email Campaign Dashboard")
st.caption(f"Last updated: May 7, 2026 at 9:42 AM  |  {date_range}")

col1, col2, col3, col4 = st.columns(4)
metrics = [
    ("📨 Emails Sent", "12,847", "+8.2% vs last period", True),
    ("✅ Delivered", "98.4%", "+0.3% vs last period", True),
    ("👁️ Open Rate", "42.6%", "+5.1% vs last period", True),
    ("🖱️ Click Rate", "18.3%", "-1.2% vs last period", False),
]
for col, (label, value, delta, is_up) in zip([col1, col2, col3, col4], metrics):
    arrow = "▲" if is_up else "▼"
    cls = "metric-up" if is_up else "metric-down"
    col.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="{cls}">{arrow} {delta}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---- Performance Over Time + Top Campaigns ----
col_left, col_right = st.columns([2, 1])

with col_left:
    st.markdown('<div class="section-header">Performance Over Time</div>', unsafe_allow_html=True)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=perf_data["Date"], y=perf_data["Opens"],
        mode="lines+markers", name="Opens %",
        line=dict(color="#1e3a5f", width=3),
        marker=dict(size=7)
    ))
    fig.add_trace(go.Scatter(
        x=perf_data["Date"], y=perf_data["Clicks"],
        mode="lines+markers", name="Clicks %",
        line=dict(color="#60a5fa", width=3, dash="dot"),
        marker=dict(size=7)
    ))
    fig.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(l=20, r=20, t=20, b=20),
        height=280,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        yaxis=dict(ticksuffix="%", gridcolor="#f0f0f0", range=[0, 60]),
        xaxis=dict(gridcolor="#f0f0f0")
    )
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.markdown('<div class="section-header">Top Performing Campaigns</div>', unsafe_allow_html=True)
    top = campaigns_df.head(4)
    for _, row in top.iterrows():
        name = row["Campaign Name"]
        short = name if len(name) <= 30 else name[:28] + "…"
        st.markdown(f"""
        <div style="background:white;border-radius:8px;padding:10px 14px;margin-bottom:8px;box-shadow:0 1px 3px rgba(0,0,0,0.06)">
            <div style="font-size:13px;font-weight:600;color:#1e3a5f;margin-bottom:3px">{short}</div>
            <span style="color:#16a34a;font-size:12px;font-weight:600">{row["Opened (%)"]}% opens</span>
            &nbsp;&nbsp;
            <span style="color:#6b7280;font-size:12px">{row["Clicked (%)"]}% clicks</span>
        </div>""", unsafe_allow_html=True)

# ---- Recent Campaigns Table ----
st.markdown("---")
st.markdown('<div class="section-header">Recent Campaigns</div>', unsafe_allow_html=True)

search = st.text_input("🔍 Search campaigns", placeholder="Filter by name…", label_visibility="collapsed")
filtered = campaigns_df[campaigns_df["Campaign Name"].str.contains(search, case=False)] if search else campaigns_df

# Color open rate column
def highlight_opens(val):
    color = "#16a34a" if val >= 45 else ("#f59e0b" if val >= 35 else "#dc2626")
    return f"color: {color}; font-weight: 600"

styled = filtered.style.applymap(highlight_opens, subset=["Opened (%)"])
st.dataframe(styled, use_container_width=True, hide_index=True, height=280)

# ---- Bar Chart: Open vs Click by Campaign ----
st.markdown("---")
st.markdown('<div class="section-header">Open vs Click Rate by Campaign</div>', unsafe_allow_html=True)
short_names = [n[:28] + "…" if len(n) > 28 else n for n in campaigns_df["Campaign Name"]]
fig2 = go.Figure()
fig2.add_trace(go.Bar(name="Open Rate %", x=short_names, y=campaigns_df["Opened (%)"], marker_color="#1e3a5f"))
fig2.add_trace(go.Bar(name="Click Rate %", x=short_names, y=campaigns_df["Clicked (%)"], marker_color="#60a5fa"))
fig2.update_layout(
    barmode="group", plot_bgcolor="white", paper_bgcolor="white",
    margin=dict(l=20, r=20, t=20, b=20), height=300,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    yaxis=dict(ticksuffix="%", gridcolor="#f0f0f0"),
    xaxis=dict(gridcolor="#f0f0f0")
)
for trace in fig2.data:
    trace.text = [f"{v}%" for v in trace.y]
    trace.textposition = "outside"
st.plotly_chart(fig2, use_container_width=True)

st.caption("LCN Consulting · Email Campaign Dashboard · Data via HubSpot")
