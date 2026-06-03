import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Purplle Store Intelligence",
    layout="wide"
)

st.title("🛍️ Purplle Store Intelligence Dashboard")

metrics = requests.get("http://127.0.0.1:8000/metrics").json()
events = requests.get("http://127.0.0.1:8000/events").json()

events_df = pd.DataFrame(events)
visitor_df = pd.read_csv("visitor_report.csv")

heatmap = requests.get(
    "http://127.0.0.1:8000/stores/STORE_001/heatmap"
).json()

heatmap_df = pd.DataFrame(
    heatmap["zones"]
)

st.subheader("🔥 Store Zone Heatmap")

heatmap_df.columns = [
    "Zone",
    "Visitors",
    "Total Dwell Time (ms)"
]
# KPI CARDS

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric(
    "Total Visitors",
    metrics["total_visitors"]
)

col2.metric(
    "Avg Dwell Time (s)",
    metrics["avg_dwell_time"]
)

col3.metric(
    "Makeup Visitors",
    metrics["makeup_visitors"]
)

col4.metric(
    "Skincare Visitors",
    metrics["skincare_visitors"]
)

billing_visitors = len(
    events_df[events_df["zone_id"] == "BILLING"]
)

col5.metric(
    "Billing Visitors",
    billing_visitors
)
conversion_rate = round(
    (billing_visitors / metrics["total_visitors"]) * 100,
    2
)

col6.metric(
    "Conversion Rate %",
    conversion_rate
)
st.divider()

# CHARTS

c1, c2 = st.columns(2)

with c1:

    zone_data = heatmap_df[["Zone", "Visitors"]]

    fig = px.pie(
        zone_data,
        values="Visitors",
        names="Zone",
        title="Zone Traffic Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    fig2 = px.bar(
        zone_data,
        x="Zone",
        y="Visitors",
        title="Zone Visitor Count"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# CUSTOMER CONVERSION FUNNEL

st.subheader("Customer Journey Funnel")

billing_visitors = len(
    events_df[events_df["zone_id"] == "BILLING"]
)
high_dwell_visitors = len(
    visitor_df[visitor_df["dwell_time_seconds"] > 10]
)
funnel_df = pd.DataFrame({
    "Stage": [
    "Entry",
    "Product Interest",
    "High Dwell",
    "Billing"
],
    "Visitors": [
    metrics["total_visitors"],
    metrics["makeup_visitors"] + metrics["skincare_visitors"],
    high_dwell_visitors,
    billing_visitors
]
})

fig_funnel = px.bar(
    funnel_df,
    x="Stage",
    y="Visitors",
    title="Customer Journey Funnel"
)

st.plotly_chart(fig_funnel, use_container_width=True)

st.divider()
# STORE HEATMAP


st.dataframe(
    heatmap_df,
    use_container_width=True
)

st.divider()
# TOP DWELL VISITORS

st.subheader("Top 10 Longest Dwell Visitors")

top_visitors = visitor_df.sort_values(
    by="dwell_time_seconds",
    ascending=False
).head(10)

top_visitors["visitor_id"] = top_visitors["visitor_id"].astype(str)

fig3 = px.bar(
    top_visitors,
    x="visitor_id",
    y="dwell_time_seconds",
    title="Top 10 Longest Dwell Visitors"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()
# AI DETECTED ANOMALIES

anomaly_data = requests.get(
    "http://127.0.0.1:8000/stores/STORE_001/anomalies"
).json()

anomaly_df = pd.DataFrame(
    anomaly_data["anomalies"]
)

st.subheader("🚨 AI Detected Anomalies")

st.dataframe(
    anomaly_df,
    use_container_width=True
)

st.divider()
# RECENT EVENTS

st.subheader("📋 Recent Events")

st.dataframe(
    events_df.tail(20),
    use_container_width=True
)