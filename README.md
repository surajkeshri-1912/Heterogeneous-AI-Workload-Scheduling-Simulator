# 🚀 AI/Cloud Scheduler Simulation for Heterogeneous AI Workloads

An advanced simulation and benchmarking framework for evaluating scheduling strategies across heterogeneous AI inference and training workloads in cloud/compute environments.

This project models real-world AI/cloud scheduling scenarios and compares multiple scheduling algorithms using performance metrics such as waiting time, turnaround time, throughput, CPU utilization, fairness, and starvation detection.

---

# 📌 Features

- Multiple Scheduling Algorithms:
  - First Come First Serve (FCFS)
  - Shortest Job First (SJF)
  - Priority Scheduling
  - Hybrid AI-Aware Scheduler
  - Round Robin Scheduling

- Advanced Performance Metrics:
  - Average Waiting Time
  - Average Turnaround Time
  - Average Response Time
  - Throughput
  - CPU Utilization
  - Fairness Index
  - Starvation Detection

- Dynamic Job Generation:
  - Realistic AI Inference Jobs
  - AI Training Jobs with Resource Constraints

- Manual Job Input Support
- Algorithm Comparison Mode
- Interactive Visualization Dashboard
- Gantt Chart Scheduling Visualization

---

# 🏗 Architecture Diagram

![Architecture Diagram](architecture_diagram.png)

---

# 🔄 Scheduling Workflow

![Scheduling Workflow](scheduling_workflow.png)

---

# 📊 Metrics Calculation Pipeline

![Metrics Pipeline](metrics_pipeline.png)

---

# 📈 Algorithm Comparison

![Algorithm Comparison](algorithm_comparison.png)

---

# 📂 Project Structure

```bash
CPU_SCHEDULING/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── __init__.py
│   └── job.py
│
├── scheduler/
│   ├── __init__.py
│   ├── algorithms.py
│   └── simulator.py
│
├── utils/
│   ├── __init__.py
│   └── generator.py
│
├── architecture_diagram.png
├── scheduling_workflow.png
├── metrics_pipeline.png
├── algorithm_comparison.png
│
└── venv/
```

---

# ⚙️ Tech Stack

- Python 3.14
- Streamlit
- Pandas
- Plotly
- Mermaid / PNG Architecture Diagrams

---

# 🧠 How It Works

1. User selects scheduling algorithm from dashboard.
2. Jobs are either:
   - Auto-generated
   - Manually entered by user.
3. Scheduler processes workload using selected algorithm.
4. Simulation engine computes execution timeline.
5. Metrics engine evaluates performance.
6. Dashboard visualizes:
   - Scheduling results
   - Gantt chart
   - Algorithm comparison charts

---

# 📊 Scheduling Metrics Explained

| Metric | Description |
|-------|------------|
| Waiting Time | Time a job waits before execution |
| Turnaround Time | Total completion time from arrival |
| Response Time | Time until first execution |
| Throughput | Jobs completed per unit time |
| CPU Utilization | Percentage CPU busy time |
| Fairness Index | Measure of scheduling fairness |
| Starvation Detection | Number of excessively delayed jobs |

---

# 🚀 Installation & Setup

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-cloud-scheduler-simulator.git
cd ai-cloud-scheduler-simulator
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

# 🖥 Dashboard Preview

The Streamlit dashboard provides:

- Scheduling Algorithm Selection
- Job Input Configuration
- Real-Time Metrics Display
- Gantt Chart Visualization
- Comparison Dashboard

---

# 🎯 Research Relevance

This project aligns with:

- **Systems for AI**
- **Computer Networks**
- **Operating Systems**
- **Cloud Computing**
- **Resource Scheduling Research**

It simulates scheduling of heterogeneous AI inference and training workloads in constrained cloud environments.

---

# 📌 Future Improvements

- Reinforcement Learning Based Dynamic Scheduler
- Kubernetes/Cloud Integration
- Real GPU Resource Allocation Simulation
- Distributed Multi-Node Scheduling
- Database Logging Support

---

# 👨‍💻 Author

**Suraj Keshri**

---

# ⭐ If You Like This Project

Give it a star on GitHub!