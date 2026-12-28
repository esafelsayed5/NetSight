import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "netsight.db"

st.set_page_config(
    page_title="NetSight Analytics",
    page_icon="📡",
    layout="wide"
)

st.sidebar.title("📡 NetSight Analytics")
st.sidebar.caption("Telecom Network Performance")

page = st.sidebar.radio(
    "Navigation",
    [
        "Network Overview",
        "Big Data Overview",
        "Hadoop & Spark",
        "Spark SQL & Parquet",
        "MongoDB",
        "Data Analytics",
        "Hypothesis Testing",
        "Machine & Deep Learning"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Software Engineering & Big Data")


@st.cache_data
def load_csv(path):
    return pd.read_csv(BASE_DIR / path)


def load_sql(query):
    with sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True) as conn:
        return pd.read_sql_query(query, conn)


def show_image(path):
    st.image(
        str(BASE_DIR / path),
        width="stretch"
    )


# ==========================================
# NETWORK OVERVIEW
# ==========================================

if page == "Network Overview":

    st.title("📡 NetSight Network Dashboard")
    st.caption("Software Engineering - Original Dataset")

    cells = load_sql("SELECT * FROM Cells")
    users = load_sql("SELECT * FROM Users")
    kpis = load_sql("SELECT * FROM KPIs")
    outages = load_sql("SELECT * FROM Outages")
    tickets = load_sql("SELECT * FROM Tickets")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Total Cells", len(cells))

    active = cells["status"].astype(str).str.lower().eq("active").sum()

    c2.metric("Active Cells", int(active))
    c3.metric("Total Users", len(users))
    c4.metric("Outages", len(outages))
    c5.metric("Tickets", len(tickets))

    st.divider()

    st.subheader("Network Cells")
    st.dataframe(cells, width="stretch")

    performance = kpis.groupby("cell_id")[
        [
            "throughput_mbps",
            "latency_ms",
            "packet_loss",
            "dropped_calls"
        ]
    ].mean().reset_index()

    performance["Health"] = performance.apply(
        lambda row: "Poor" if (
            row["latency_ms"] > 30
            or row["packet_loss"] > 1
            or row["throughput_mbps"] < 50
        ) else "Good",
        axis=1
    )

    st.subheader("Cell Performance")

    st.dataframe(
        performance.round(2),
        width="stretch"
    )

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Average Throughput (Mbps)")
        st.bar_chart(
            performance.set_index("cell_id")[
                "throughput_mbps"
            ]
        )

    with c2:
        st.subheader("Average Latency (ms)")
        st.bar_chart(
            performance.set_index("cell_id")[
                "latency_ms"
            ]
        )

    st.subheader("Network Health")

    st.bar_chart(
        performance["Health"].value_counts()
    )

    poor = performance[
        performance["Health"] == "Poor"
    ]

    if not poor.empty:
        for _, row in poor.iterrows():
            st.error(
                f"Alert: Cell {int(row['cell_id'])} "
                "has poor network performance."
            )
    else:
        st.success("All cells have good performance.")


    st.divider()
    st.subheader("AI Ticket Assistant")

    from gpt_assistant import analyze_ticket

    if not tickets.empty:

        selected_id = st.selectbox(
            "Select a Ticket",
            tickets["ticket_id"].tolist()
        )

        ticket = tickets[
            tickets["ticket_id"] == selected_id
        ].iloc[0]

        st.write("Title:", ticket["title"])
        st.write("Description:", ticket["description"])
        st.write("Priority:", ticket["priority"])
        st.write("Status:", ticket["status"])

        mode = st.radio(
            "Analysis Mode",
            ["Offline Demo", "OpenAI GPT"],
            horizontal=True
        )

        if st.button("Analyze Ticket"):

            if mode == "OpenAI GPT":

                with st.spinner("Analyzing ticket..."):
                    result = analyze_ticket(
                        ticket["title"],
                        ticket["description"]
                    )

                if result.startswith(("API Error", "API key")):
                    st.error(result)
                else:
                    st.subheader("GPT Analysis")
                    st.write(result)

            else:
                st.info("Offline demo using predefined rules. No GPT request.")

                solutions = {
                    "Slow Internet": [
                        "Network congestion or weak signal.",
                        "Check signal strength.",
                        "Review cell throughput.",
                        "Check network congestion."
                    ],
                    "Connection Problem": [
                        "Coverage or connectivity issue.",
                        "Check network coverage.",
                        "Restart the device.",
                        "Check cell availability."
                    ],
                    "No Network": [
                        "Possible cell outage.",
                        "Check cell status.",
                        "Review active outages.",
                        "Contact the maintenance team."
                    ],
                    "High Latency": [
                        "Network congestion or routing issue.",
                        "Measure network latency.",
                        "Check packet loss.",
                        "Review network traffic."
                    ],
                    "Network Congestion": [
                        "High network traffic.",
                        "Check cell utilization.",
                        "Review peak traffic hours.",
                        "Evaluate load balancing."
                    ]
                }

                solution = solutions.get(
                    ticket["title"],
                    [
                        "Undetermined network issue.",
                        "Check network KPIs.",
                        "Review outage records.",
                        "Contact technical support."
                    ]
                )

                st.markdown("**Ticket Summary**")
                st.write(ticket["title"])

                st.markdown("**Possible Cause**")
                st.write(solution[0])

                st.markdown("**Troubleshooting Steps**")
                for i, step in enumerate(solution[1:], 1):
                    st.write(f"{i}. {step}")

    else:
        st.info("No tickets available.")

    st.divider()

    st.subheader("Hadoop MapReduce Results")

    hadoop_path = (
        BASE_DIR / "mapreduce/throughput_results.txt"
    )

    if hadoop_path.exists():

        hadoop = pd.read_csv(
            hadoop_path,
            sep="\t",
            header=None,
            names=["cell_id", "avg_throughput"]
        )

        st.dataframe(hadoop, width="stretch")

        st.bar_chart(
            hadoop.set_index("cell_id")[
                "avg_throughput"
            ]
        )

        st.success(
            "Hadoop MapReduce results loaded successfully."
        )

    st.subheader("Network Outages")
    st.dataframe(outages, width="stretch")

    st.subheader("Support Tickets")
    st.dataframe(tickets, width="stretch")

    with st.expander("Network Users"):
        st.dataframe(users, width="stretch")

    with st.expander("Raw KPI Records"):
        st.dataframe(kpis, width="stretch")


# ==========================================
# BIG DATA OVERVIEW
# ==========================================

elif page == "Big Data Overview":

    st.title("📊 Big Data Overview")
    st.caption("Simulated Telecom Network Dataset")

    summary = pd.read_csv(
        BASE_DIR / "analytics/summary_statistics.csv",
        index_col=0
    )

    cells = load_csv(
        "analytics/cell_statistics.csv"
    )

    mongo = load_csv(
        "mongodb/cell_results.csv"
    )

    total_records = int(
        summary.loc["count", "throughput_mbps"]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "KPI Records",
        f"{total_records:,}"
    )

    c2.metric(
        "Network Cells",
        len(cells)
    )

    c3.metric(
        "Avg. Throughput (Mbps)",
        f"{summary.loc['mean', 'throughput_mbps']:.2f}"
    )

    c4.metric(
        "Average Latency (ms)",
        f"{summary.loc['mean', 'latency_ms']:.2f}"
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Total Dropped Calls",
        f"{mongo['total_dropped_calls'].sum():,}"
    )

    c2.metric(
        "Average Packet Loss",
        f"{summary.loc['mean', 'packet_loss']:.2f}%"
    )

    st.divider()

    st.subheader("Dataset Sizes")

    datasets = pd.DataFrame({
        "Dataset": [
            "Small",
            "Medium",
            "Large"
        ],
        "Records": [
            10000,
            100000,
            1000000
        ]
    })

    st.dataframe(datasets, width="stretch")

    st.bar_chart(
        datasets.set_index("Dataset")
    )

    st.subheader("Average Throughput per Cell")

    st.bar_chart(
        cells.set_index("cell_id")[
            "throughput_mbps"
        ]
    )

    st.subheader("Average Latency per Cell")

    st.bar_chart(
        cells.set_index("cell_id")[
            "latency_ms"
        ]
    )

    st.info(
        "The Big Data dataset contains simulated telecom "
        "KPI records and is separate from the original "
        "Software Engineering dataset."
    )


# ==========================================
# HADOOP AND SPARK
# ==========================================

elif page == "Hadoop & Spark":

    st.title("⚡ Hadoop MapReduce vs Spark RDD")

    benchmark = load_csv(
        "bigdata/benchmark_results.csv"
    )

    performance = benchmark.groupby("records")[
        [
            "hadoop_seconds",
            "spark_seconds"
        ]
    ].mean()

    st.subheader("Average Execution Time")

    st.dataframe(
        performance.round(3),
        width="stretch"
    )

    st.bar_chart(performance)

    st.line_chart(performance)

    st.subheader("Individual Benchmark Runs")

    st.dataframe(
        benchmark,
        width="stretch"
    )

    st.info(
        "Hadoop achieved lower execution times in our "
        "local benchmark. Spark initialization overhead "
        "may contribute to this difference."
    )

    st.subheader("Dropped Calls per Cell")

    mongo = load_csv(
        "mongodb/cell_results.csv"
    )

    st.bar_chart(
        mongo.set_index("cell_id")[
            "total_dropped_calls"
        ]
    )

    st.success(
        "Hadoop, Spark RDD and MongoDB dropped-call "
        "results matched in the one-million-record test."
    )


# ==========================================
# SPARK SQL AND PARQUET
# ==========================================

elif page == "Spark SQL & Parquet":

    st.title("🗄️ Spark SQL & Parquet")

    parquet = load_csv(
        "bigdata/parquet_comparison.csv"
    )

    csv_time = parquet["csv_seconds"].mean()

    parquet_time = parquet[
        "parquet_seconds"
    ].mean()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "CSV Query Time",
        f"{csv_time:.3f} s"
    )

    c2.metric(
        "Parquet Query Time",
        f"{parquet_time:.3f} s"
    )

    c3.metric(
        "Parquet Speedup",
        f"{csv_time / parquet_time:.2f}x"
    )

    st.subheader("Query Time Comparison")

    st.dataframe(
        parquet,
        width="stretch"
    )

    st.bar_chart(
        parquet.set_index("run")[
            [
                "csv_seconds",
                "parquet_seconds"
            ]
        ]
    )

    st.subheader("Storage Size Comparison")

    csv_bytes = 49656737
    parquet_bytes = 9406338

    storage = pd.DataFrame({
        "Format": ["CSV", "Parquet"],
        "Size (MB)": [
            csv_bytes / 1000000,
            parquet_bytes / 1000000
        ]
    })

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "CSV Size",
        f"{csv_bytes / 1000000:.2f} MB"
    )

    c2.metric(
        "Parquet Size",
        f"{parquet_bytes / 1000000:.2f} MB"
    )

    c3.metric(
        "Storage Reduction",
        f"{(1 - parquet_bytes / csv_bytes) * 100:.2f}%"
    )

    st.bar_chart(
        storage.set_index("Format")
    )

    st.success(
        "CSV and Parquet query results matched."
    )

    st.subheader("Spark SQL Results per Cell")

    sql = load_csv(
        "mongodb/spark_sql_results.csv"
    )

    st.dataframe(
        sql,
        width="stretch"
    )

    st.bar_chart(
        sql.set_index("cell_id")[
            "avg_throughput"
        ]
    )

    st.bar_chart(
        sql.set_index("cell_id")[
            "avg_latency"
        ]
    )


# ==========================================
# MONGODB
# ==========================================

elif page == "MongoDB":

    st.title("🍃 MongoDB Network Analytics")

    mongo = load_csv(
        "mongodb/cell_results.csv"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Imported Documents",
        "1,000,000"
    )

    c2.metric(
        "Network Cells",
        len(mongo)
    )

    c3.metric(
        "Total Dropped Calls",
        f"{mongo['total_dropped_calls'].sum():,}"
    )

    st.subheader("Aggregation Results")

    st.dataframe(
        mongo,
        width="stretch"
    )

    st.subheader("Average Throughput per Cell")

    st.bar_chart(
        mongo.set_index("cell_id")[
            "avg_throughput"
        ]
    )

    st.subheader("Average Latency per Cell")

    st.bar_chart(
        mongo.set_index("cell_id")[
            "avg_latency"
        ]
    )

    st.subheader("Top 10 Cells by Dropped Calls")

    top = mongo.nlargest(
        10,
        "total_dropped_calls"
    )

    st.bar_chart(
        top.set_index("cell_id")[
            "total_dropped_calls"
        ]
    )

    st.dataframe(top, width="stretch")

    st.success(
        "MongoDB results matched Hadoop dropped-call "
        "counts and Spark SQL performance results."
    )

    st.subheader("MongoDB vs Relational Database")

    st.markdown(
        (
            BASE_DIR /
            "mongodb/database_comparison.md"
        ).read_text()
    )


# ==========================================
# DATA ANALYTICS
# ==========================================

elif page == "Data Analytics":

    st.title("📈 Data Exploration & Analytics")

    summary = pd.read_csv(
        BASE_DIR / "analytics/summary_statistics.csv",
        index_col=0
    )

    cells = load_csv(
        "analytics/cell_statistics.csv"
    )

    st.subheader("Summary Statistics")

    st.dataframe(
        summary.round(3),
        width="stretch"
    )

    st.subheader("Cell Statistics")

    st.dataframe(
        cells.round(3),
        width="stretch"
    )

    st.subheader("Correlation Heatmap")

    show_image(
        "analytics/correlation_heatmap.png"
    )

    st.subheader("KPI Distributions")

    c1, c2 = st.columns(2)

    with c1:
        show_image(
            "analytics/throughput_distribution.png"
        )

    with c2:
        show_image(
            "analytics/latency_distribution.png"
        )

    st.subheader("Throughput Analysis")

    show_image(
        "analytics/cell_throughput.png"
    )

    st.subheader("Latency Analysis")

    show_image(
        "analytics/cell_latency.png"
    )


# ==========================================
# HYPOTHESIS TESTING
# ==========================================

elif page == "Hypothesis Testing":

    st.title("🧪 Statistical Hypothesis Testing")

    hypothesis = load_csv(
        "analytics/hypothesis_results.csv"
    )

    h = hypothesis.iloc[0]

    st.markdown("**H0:** Mean dropped calls at high latency are less than or equal to those at low latency.")

    st.markdown("**H1:** Mean dropped calls at high latency are greater than those at low latency.")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "T Statistic",
        f"{h['T Statistic']:.3f}"
    )

    c2.metric(
        "P Value",
        f"{h['P Value']:.3e}"
    )

    c3.metric(
        "Significance Level",
        h["Significance Level"]
    )

    st.metric(
        "Decision",
        h["Decision"]
    )

    comparison = pd.DataFrame({
        "Latency Group": [
            "Low Latency",
            "High Latency"
        ],
        "Average Dropped Calls": [
            h["Low Latency Average Dropped Calls"],
            h["High Latency Average Dropped Calls"]
        ]
    })

    st.subheader("Dropped Calls Comparison")

    st.bar_chart(
        comparison.set_index("Latency Group")
    )

    st.dataframe(
        hypothesis,
        width="stretch"
    )

    st.success(
        "The null hypothesis was rejected. Higher "
        "latency is associated with more dropped calls "
        "in the simulated dataset."
    )


# ==========================================
# MACHINE AND DEEP LEARNING
# ==========================================

elif page == "Machine & Deep Learning":

    st.title("🤖 Machine Learning & Deep Learning")

    models = load_csv(
        "ml/model_comparison.csv"
    )

    st.caption(
        "Throughput Prediction using Random Forest and DNN"
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Training Pool",
        "800,378"
    )

    c2.metric(
        "Testing Records",
        "199,622"
    )

    st.subheader("Model Performance Comparison")

    st.dataframe(
        models.round(4),
        width="stretch"
    )

    best = models.loc[
        models["RMSE"].idxmin()
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Best RMSE",
        f"{models['RMSE'].min():.3f}"
    )

    c2.metric(
        "Best MAE",
        f"{models['MAE'].min():.3f}"
    )

    c3.metric(
        "Best R2",
        f"{models['R2'].max():.4f}"
    )

    st.metric(
        "Best Model by RMSE",
        best["Model"]
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        show_image(
            "ml/comparison_rmse.png"
        )

    with c2:
        show_image(
            "ml/comparison_mae.png"
        )

    with c3:
        show_image(
            "ml/comparison_r2.png"
        )

    st.subheader("DNN Training History")

    show_image(
        "ml/dnn_training_loss.png"
    )

    st.subheader("Model Architecture")

    st.code(
        "Input Layer: 4 Features\n"
        "Hidden Layer 1: 64 Neurons - ReLU\n"
        "Hidden Layer 2: 32 Neurons - ReLU\n"
        "Hidden Layer 3: 16 Neurons - ReLU\n"
        "Output Layer: 1 Neuron\n"
        "Optimizer: Adam\n"
        "Epochs: 20\n"
        "Batch Size: 1024\n"
        "Validation Split: 10%",
        language="text"
    )

    st.info(
        "Both models used the same held-out test dataset. "
        "Random Forest achieved better results in this "
        "experiment. The DNN reserved 10% of the training "
        "pool for validation."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "NetSight Analytics | Telecom KPI Monitoring | "
    "Software Engineering & Big Data"
)
