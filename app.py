import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest
from datetime import datetime
import time

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="NOC",
    page_icon="",
    layout="wide"
)

# -------------------- PROFESSIONAL ENTERPRISE UI --------------------
st.markdown("""
<style>

/* Background */
body {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: #e2e8f0;
    font-family: 'Segoe UI', sans-serif;
}

/* Title */
.main-title {
    font-size: 34px;
    font-weight: 600;
    text-align: center;
    color: #38bdf8;
    letter-spacing: 0.5px;
}

/* KPI Cards */
.glass-card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(8px);
    border-radius: 14px;
    padding: 25px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.1);
    transition: all 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-5px);
    border: 1px solid #38bdf8;
    box-shadow: 0 8px 20px rgba(0,0,0,0.4);
}

/* Alert */
.alert-banner {
    padding: 16px;
    background-color: #dc2626;
    color: white;
    font-weight: 600;
    text-align: center;
    border-radius: 8px;
    margin-bottom: 15px;
}

/* Buttons */
.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 6px;
    padding: 6px 18px;
    border: none;
    font-weight: 500;
}

.stButton>button:hover {
    background-color: #1d4ed8;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0f172a;
}

</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown('<div class="main-title">Enterprise NOC Monitoring</div>', unsafe_allow_html=True)
st.markdown("---")

# -------------------- SESSION STATE --------------------
if "live_data" not in st.session_state:
    st.session_state.live_data = pd.DataFrame(columns=[
        "timestamp","bandwidth","latency","packet_loss","throughput"
    ])

if "running" not in st.session_state:
    st.session_state.running = False

# -------------------- SIDEBAR --------------------
st.sidebar.title("Control Panel")

if st.sidebar.button("Start Monitoring"):
    st.session_state.running = True

if st.sidebar.button("Stop Monitoring"):
    st.session_state.running = False

refresh_speed = st.sidebar.slider("Refresh Speed (seconds)", 1, 5, 2)

st.sidebar.markdown("---")
st.sidebar.write("Status:", "Running" if st.session_state.running else "Stopped")

alert_placeholder = st.empty()

# -------------------- KPI CARD FUNCTION --------------------
def professional_card(title, value, unit=""):
    st.markdown(f"""
    <div class="glass-card">
        <h4 style="color:#94a3b8;">{title}</h4>
        <h2 style="color:#38bdf8; margin-top:10px;">
            {round(value,2)} {unit}
        </h2>
    </div>
    """, unsafe_allow_html=True)

# -------------------- LIVE MONITORING --------------------
if st.session_state.running:

    new_row = {
        "timestamp": datetime.now(),
        "bandwidth": np.random.normal(100, 20),
        "latency": np.random.normal(20, 5),
        "packet_loss": abs(np.random.normal(1, 0.4)),
        "throughput": np.random.normal(200, 40)
    }

    new_df = pd.DataFrame([new_row])
    st.session_state.live_data = pd.concat(
        [st.session_state.live_data, new_df]
    ).tail(100)

    data = st.session_state.live_data.copy()

    # ---------------- AI Anomaly Detection ----------------
    if len(data) > 20:
        model = IsolationForest(contamination=0.05)
        features = data[["bandwidth","latency","packet_loss","throughput"]]
        data["anomaly"] = model.fit_predict(features)
        data["anomaly_label"] = data["anomaly"].map({1:"Normal",-1:"Anomaly"})
    else:
        data["anomaly_label"] = "Normal"

    last_status = data["anomaly_label"].iloc[-1]

    if last_status == "Anomaly":
        alert_placeholder.markdown(
            '<div class="alert-banner">⚠ Critical Network Anomaly Detected</div>',
            unsafe_allow_html=True
        )
    else:
        alert_placeholder.empty()

    # ---------------- KPI DISPLAY ----------------
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        professional_card("Bandwidth", data["bandwidth"].iloc[-1], "MB")

    with col2:
        professional_card("Latency", data["latency"].iloc[-1], "ms")

    with col3:
        professional_card("Packet Loss", data["packet_loss"].iloc[-1], "%")

    with col4:
        professional_card("Throughput", data["throughput"].iloc[-1], "Mbps")

    # ---------------- LIVE CHART ----------------
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=data["timestamp"],
        y=data["bandwidth"],
        mode="lines",
        line=dict(color="#38bdf8", width=2)
    ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font=dict(color="#e2e8f0"),
        title="Live Bandwidth Monitoring",
        title_font=dict(size=18),
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    time.sleep(refresh_speed)
    st.rerun()
