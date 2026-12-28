FROM python:3.10-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

COPY requirements-dashboard.txt .

RUN pip install --no-cache-dir -r requirements-dashboard.txt

RUN useradd -m -u 10001 netsight

COPY dashboard.py gpt_assistant.py netsight.db ./

COPY analytics/*.csv ./analytics/
COPY analytics/*.png ./analytics/

COPY bigdata/benchmark_results.csv ./bigdata/
COPY bigdata/parquet_comparison.csv ./bigdata/

COPY mapreduce/throughput_results.txt ./mapreduce/

COPY mongodb/cell_results.csv ./mongodb/
COPY mongodb/spark_sql_results.csv ./mongodb/
COPY mongodb/database_comparison.md ./mongodb/

COPY ml/model_comparison.csv ./ml/
COPY ml/*.png ./ml/

RUN chown -R netsight:netsight /app

USER netsight

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=10s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health', timeout=5)" || exit 1

CMD ["streamlit", "run", "dashboard.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]
