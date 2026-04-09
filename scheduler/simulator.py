import pandas as pd
from scheduler.algorithms import fcfs, sjf, priority_sched, hybrid_sched, round_robin


def simulate(jobs, algorithm, quantum=3):
    results = []
    gantt = []
    current_time = 0
    total_burst = sum(job.burst_time for job in jobs)

    if algorithm == "Round Robin":
        rr_results = round_robin([job for job in jobs], quantum)
        finish_map = {}
        first_start_map = {}

        for job, start, finish in rr_results:
            gantt.append({"Task": job.job_id, "Start": start, "Finish": finish, "Type": job.job_type})
            finish_map[job.job_id] = finish
            if job.job_id not in first_start_map:
                first_start_map[job.job_id] = start
            current_time = max(current_time, finish)

        for job in jobs:
            turnaround = finish_map[job.job_id] - job.arrival_time
            waiting = turnaround - job.burst_time
            response = first_start_map[job.job_id] - job.arrival_time
            results.append({
                "Job ID": job.job_id,
                "Waiting": waiting,
                "Turnaround": turnaround,
                "Response": response,
                "Burst": job.burst_time
            })

    else:
        if algorithm == "FCFS":
            scheduled = fcfs(jobs)
        elif algorithm == "SJF":
            scheduled = sjf(jobs)
        elif algorithm == "Priority":
            scheduled = priority_sched(jobs)
        else:
            scheduled = hybrid_sched(jobs)

        for job in scheduled:
            start = max(current_time, job.arrival_time)
            finish = start + job.burst_time
            waiting = start - job.arrival_time
            turnaround = finish - job.arrival_time

            gantt.append({"Task": job.job_id, "Start": start, "Finish": finish, "Type": job.job_type})
            results.append({
                "Job ID": job.job_id,
                "Waiting": waiting,
                "Turnaround": turnaround,
                "Response": waiting,
                "Burst": job.burst_time
            })

            current_time = finish

    df = pd.DataFrame(results)
    gantt_df = pd.DataFrame(gantt)

    avg_wait = round(df['Waiting'].mean(), 2)
    avg_turnaround = round(df['Turnaround'].mean(), 2)
    avg_response = round(df['Response'].mean(), 2)
    throughput = round(len(jobs) / current_time, 3) if current_time else 0
    cpu_util = round((total_burst / current_time) * 100, 2) if current_time else 0
    fairness = round(1 / (1 + df['Waiting'].std()), 3) if len(df) > 1 else 1
    starved_jobs = int((df['Waiting'] > 10).sum())

    metrics = {
        "Avg Waiting": avg_wait,
        "Avg Turnaround": avg_turnaround,
        "Avg Response": avg_response,
        "Throughput": throughput,
        "CPU Utilization %": cpu_util,
        "Fairness Index": fairness,
        "Starved Jobs": starved_jobs
    }

    return df, gantt_df, metrics


def compare_algorithms(jobs):
    algos = ["FCFS", "SJF", "Priority", "Hybrid", "Round Robin"]
    comparison = []

    for algo in algos:
        df, _, metrics = simulate([job for job in jobs], algo)
        comparison.append({"Algorithm": algo, **metrics})

    return pd.DataFrame(comparison)        