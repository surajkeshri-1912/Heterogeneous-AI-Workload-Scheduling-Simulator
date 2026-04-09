import streamlit as st
import plotly.express as px
import pandas as pd
from scheduler.simulator import simulate, compare_algorithms
from utils.generator import generate_jobs
from models.job import AIJob

st.set_page_config(page_title="AI Scheduler Simulator", layout="wide")

st.markdown("# 🚀 AI/Cloud Scheduler Simulation Dashboard")
st.caption("Benchmark scheduling algorithms for heterogeneous AI inference and training workloads")

algorithm = st.sidebar.selectbox(
    "📌 Select Scheduling Algorithm",
    ["FCFS", "SJF", "Priority", "Hybrid", "Round Robin"]
)

quantum = st.sidebar.slider("⏱ Round Robin Quantum", 1, 10, 3)
mode = st.sidebar.radio("Job Input Mode", ["Auto Generate", "Manual Input"])

jobs = []

if mode == "Auto Generate":
    num_jobs = st.sidebar.slider("📦 Number of Jobs", 5, 20, 10)
    jobs = generate_jobs(num_jobs)

else:
    st.subheader("📝 Manual Job Input")
    manual_df = st.data_editor(
        pd.DataFrame([
            {"job_id": "J1", "job_type": "Inference", "arrival_time": 0, "burst_time": 4, "priority": 1, "cpu_req": 2, "gpu_req": 1, "memory_req": 4},
            {"job_id": "J2", "job_type": "Training", "arrival_time": 2, "burst_time": 10, "priority": 4, "cpu_req": 4, "gpu_req": 2, "memory_req": 12}
        ]),
        num_rows="dynamic",
        use_container_width=True
    )

    for _, row in manual_df.iterrows():
        jobs.append(AIJob(**row.to_dict()))

st.subheader("📋 Current Workload")
st.dataframe(pd.DataFrame([vars(job) for job in jobs]), use_container_width=True)

if st.button("▶ Run Simulation"):
    df, gantt_df, metrics = simulate(jobs, algorithm, quantum)

    st.subheader("📊 Advanced Performance Metrics")
    cols = st.columns(len(metrics))
    for i, (k, v) in enumerate(metrics.items()):
        cols[i].metric(k, v)

    st.subheader("📑 Scheduling Results")
    st.dataframe(df, use_container_width=True)

    st.subheader("📈 Gantt Timeline")
    fig = px.timeline(gantt_df, x_start="Start", x_end="Finish", y="Task", color="Type")
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("📉 Waiting Time Distribution")
    wait_fig = px.bar(df, x="Job ID", y="Waiting", color="Job ID")
    st.plotly_chart(wait_fig, use_container_width=True)

if st.button("📊 Compare All Algorithms"):
    comp_df = compare_algorithms(jobs)

    st.subheader("🏆 Algorithm Comparison")
    st.dataframe(comp_df, use_container_width=True)

    compare_fig = px.bar(comp_df, x="Algorithm", y="Avg Waiting", color="Algorithm")
    st.plotly_chart(compare_fig, use_container_width=True)