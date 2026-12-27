
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "netsight.db"
HADOOP_PATH = BASE_DIR / "mapreduce" / "throughput_results.txt"

st.set_page_config(
    page_title="NetSight Dashboard",
    layout="wide"
)

st.title("NetSight - Network Monitoring Dashboard")
st.write("Network Performance Monitoring and Big Data Analytics")

# Load database
conn = sqlite3.connect(str(DB_PATH))

cells = pd.read_sql_query("SELECT * FROM Cells", conn)
users = pd.read_sql_query("SELECT * FROM Users", conn)
kpis = pd.read_sql_query("SELECT * FROM KPIs", conn)
outages = pd.read_sql_query("SELECT * FROM Outages", conn)
tickets = pd.read_sql_query("SELECT * FROM Tickets", conn)

conn.close()

# Overview
st.header("Network Overview")

active_cells = (
    cells["status"].astype(str).str.lower().eq("active").sum()
    if "status" in cells.columns
    else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Cells", len(cells))
col2.metric("Active Cells", active_cells)
col3.metric("Total Tickets", len(tickets))

# Network performance
st.header("Network Performance")

performance = kpis.groupby("cell_id", as_index=False).agg(
    throughput_mbps=("throughput_mbps", "mean"),
    latency_ms=("latency_ms", "mean"),
    packet_loss=("packet_loss", "mean"),
    dropped_calls=("dropped_calls", "sum")
)

performance = performance.round(2)

if "cell_name" in cells.columns:
    performance = performance.merge(
        cells[["cell_id", "cell_name"]],
        on="cell_id",
        how="left"
    )
    performance["Cell"] = performance["cell_name"].fillna(
        performance["cell_id"].astype(str)
    )
else:
    performance["Cell"] = performance["cell_id"].apply(
        lambda x: f"Cell_{chr(64 + int(x))}"
    )

st.dataframe(performance, width="stretch")

# Throughput chart
st.subheader("Average Throughput per Cell")

st.bar_chart(
    performance.set_index("Cell")["throughput_mbps"]
)

# Latency chart
st.subheader("Average Latency per Cell")

st.bar_chart(
    performance.set_index("Cell")["latency_ms"]
)

# Network health
st.header("Network Health Analysis")

def classify_health(row):
    if (
        row["latency_ms"] > 30
        or row["packet_loss"] > 1
        or row["throughput_mbps"] < 50
    ):
        return "Poor"
    return "Good"

performance["Health"] = performance.apply(
    classify_health,
    axis=1
)

st.dataframe(
    performance[[
        "Cell",
        "throughput_mbps",
        "latency_ms",
        "packet_loss",
        "Health"
    ]],
    width="stretch"
)

st.subheader("Network Health Summary")

health_summary = performance["Health"].value_counts()

st.bar_chart(health_summary)

# Alerts
st.header("Network Alerts")

poor_cells = performance[
    performance["Health"] == "Poor"
]

if poor_cells.empty:
    st.success("All cells are performing well.")
else:
    for _, row in poor_cells.iterrows():
        st.error(
            f"Alert: {row['Cell']} has poor network performance!"
        )

# Hadoop MapReduce results
st.header("Hadoop MapReduce Results")

st.write(
    "Average throughput calculated using Hadoop MapReduce."
)

try:
    hadoop_df = pd.read_csv(
        HADOOP_PATH,
        sep="\t",
        header=None,
        names=[
            "Cell ID",
            "Average Throughput (Mbps)"
        ]
    )

    hadoop_df["Cell ID"] = pd.to_numeric(
        hadoop_df["Cell ID"]
    )

    hadoop_df["Cell"] = hadoop_df["Cell ID"].apply(
        lambda x: f"Cell_{chr(64 + int(x))}"
    )

    st.subheader("Hadoop Throughput Table")

    st.dataframe(
        hadoop_df[[
            "Cell",
            "Average Throughput (Mbps)"
        ]],
        width="stretch"
    )

    st.subheader("Hadoop Throughput Chart")

    st.bar_chart(
        hadoop_df.set_index("Cell")[
            "Average Throughput (Mbps)"
        ]
    )

    st.success(
        "Hadoop MapReduce results loaded successfully!"
    )

except FileNotFoundError:
    st.warning("Hadoop results file not found.")

except Exception as e:
    st.error(f"Error loading Hadoop results: {e}")
