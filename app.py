import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Delivery Performance & Logistics Efficiency Dashboard")
st.markdown("""
### Supply Chain Performance Overview
Monitor delivery efficiency, shipment performance,
and logistics risk indicators across global operations.
""")

# -----------------------------
# KPI Section
# -----------------------------

kpi_df = pd.read_excel(
    "APL_Project_Analysis.xlsx",
    sheet_name="Executive KPIs"
)

st.subheader("Executive KPIs")

# Convert KPI table into dictionary
kpis = dict(zip(kpi_df['Metric'], kpi_df['Value']))

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{int(kpis['Total Orders']):,}"
)

col2.metric(
    "On-Time Delivery Rate",
    f"{kpis['On-Time Delivery Rate (%)']:.2f}%"
)

col3.metric(
    "Average Delay Gap",
    f"{kpis['Average Delay Gap (Days)']:.2f} Days"
)

col4.metric(
    "Late Delivery Risk",
    f"{kpis['Late Delivery Risk (%)']:.2f}%"
)

st.divider()
# -----------------------------
# Shipping Mode Analysis
# -----------------------------

shipping_df = pd.read_excel(
    "APL_Project_Analysis.xlsx",
    sheet_name="Shipping Mode Analysis"
)

st.subheader("Figure 1: Shipping Mode Efficiency Analysis")

fig1 = px.bar(
    shipping_df,
    x="Shipping Mode",
    y="mean",
    text="mean"
)

st.plotly_chart(fig1, use_container_width=True)

# -----------------------------
# Shipment Volume Analysis
# -----------------------------

st.subheader("Figure 2: Shipment Volume by Shipping Mode")

fig2 = px.bar(
    shipping_df,
    x="Shipping Mode",
    y="count",
    text="count"
)

st.plotly_chart(fig2, use_container_width=True)
st.divider()
# -----------------------------
# Market Analysis
# -----------------------------

market_df = pd.read_excel(
    "APL_Project_Analysis.xlsx",
    sheet_name="Market Analysis"
)

st.subheader("Figure 3: Market Delay Analysis")

fig3 = px.bar(
    market_df,
    x="Market",
    y="Delay_Gap",
    text="Delay_Gap"
)

st.plotly_chart(fig3, use_container_width=True)
st.divider()
# -----------------------------
# Insights Section
# -----------------------------

st.subheader("Executive Insights")

st.markdown("""
- Shipping modes show different delivery performances.
- Certain markets experience higher delay gaps.
- Shipment volume is concentrated in selected shipping modes.
- Logistics efficiency can be improved through optimized mode selection and regional planning.
""")