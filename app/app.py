import streamlit as st
import plotly.express as px
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.database import init_db, get_history, get_alerts

st.set_page_config(page_title="Weather Alert Pipeline", layout="wide")
init_db()

page = st.sidebar.selectbox("Navigate", ["Live Monitor", "History", "Alerts Log"])

# --- PAGE 1: LIVE MONITOR ---
if page == "Live Monitor":
    st.title("🌤️ Live Weather Monitor")
    df = get_history(hours=1)
    if df.empty:
        st.warning("No data yet. Run scheduler.py first.")
    else:
        latest = df.groupby("city").first().reset_index()
        for _, row in latest.iterrows():
            st.subheader(f"📍 {row['city']}")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("🌡️ Temperature", f"{row['temp']}°C")
            col2.metric("💧 Humidity", f"{row['humidity']}%")
            col3.metric("💨 Wind Speed", f"{row['wind_speed']:.1f} km/h")
            col4.metric("🌥️ Condition", row['description'].title())

# --- PAGE 2: HISTORY ---
elif page == "History":
    st.title("📈 Weather History (Last 24h)")
    df = get_history(hours=24)
    if df.empty:
        st.warning("No historical data yet.")
    else:
        metric = st.selectbox("Select Metric", ["temp", "humidity", "wind_speed"])
        fig = px.line(df, x="timestamp", y=metric, color="city",
                      title=f"{metric.replace('_', ' ').title()} over Time")
        st.plotly_chart(fig, use_container_width=True)

# --- PAGE 3: ALERTS LOG ---
elif page == "Alerts Log":
    st.title("🔔 Alerts Log")
    df = get_alerts()
    if df.empty:
        st.info("No alerts triggered yet.")
    else:
        st.dataframe(df, use_container_width=True)
        fig = px.bar(df, x="city", color="alert_type",
                     title="Alerts by City and Type")
        st.plotly_chart(fig, use_container_width=True)