
import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="NetSight Dashboard", layout="wide")

st.title("NetSight - Network Monitoring Dashboard")

conn = sqlite3.connect("netsight.db")

cells = pd.read_sql_query("SELECT * FROM Cells", conn)
kpis = pd.read_sql_query("SELECT * FROM KPIs", conn)
tickets = pd.read_sql_query("SELECT * FROM Tickets", conn)
outages = pd.read_sql_query("SELECT * FROM Outages", conn)

conn.close()

# Network Overview
st.header("Network Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Cells", len(cells))
col2.metric("Active Cells", (cells["status"] == "Active").sum())
col3.metric("Total Tickets", len(tickets))

# Network Performance
st.header("Network Performance")

report = kpis.groupby("cell_id")[
    ["throughput_mbps", "latency_ms", "packet_loss"]
].mean().round(2)

report = report.merge(
    cells[["cell_id", "cell_name"]],
    on="cell_id"
)

st.dataframe(report, width="stretch")

# Throughput Chart
st.header("Average Throughput by Cell")
st.bar_chart(report.set_index("cell_name")["throughput_mbps"])

# Latency Chart
st.header("Average Latency by Cell")
st.bar_chart(report.set_index("cell_name")["latency_ms"])

# Network Tickets
st.header("Network Tickets")
st.dataframe(tickets, width="stretch")

# Network Outages
st.header("Network Outages")
st.dataframe(outages, width="stretch")

# Network Health Status
st.header("Network Health Status")

report["status"] = report.apply(
    lambda x: "Poor"
    if x["latency_ms"] > 30
    or x["packet_loss"] > 1
    or x["throughput_mbps"] < 50
    else "Good",
    axis=1
)

st.dataframe(
    report[[
        "cell_name",
        "throughput_mbps",
        "latency_ms",
        "packet_loss",
        "status"
    ]],
    width="stretch"
)

# Network Health Summary
st.subheader("Network Health Summary")
st.bar_chart(report["status"].value_counts())

# Network Alerts
st.header("Network Alerts")

poor_cells = report[report["status"] == "Poor"]

if not poor_cells.empty:
    for _, cell in poor_cells.iterrows():
        st.error(
            f"Network Alert: {cell['cell_name']} has poor performance!"
        )
else:
    st.success("All network cells are performing well!")

