def fcfs(jobs):
    return sorted(jobs, key=lambda x: x.arrival_time)


def sjf(jobs):
    return sorted(jobs, key=lambda x: x.burst_time)


def priority_sched(jobs):
    return sorted(jobs, key=lambda x: x.priority)


def hybrid_sched(jobs):
    return sorted(jobs, key=lambda x: (0 if x.job_type == 'Inference' else 1, x.priority, x.arrival_time))


def round_robin(jobs, quantum=3):
    queue = sorted(jobs, key=lambda x: x.arrival_time)
    result = []
    time = 0

    remaining = {job.job_id: job.burst_time for job in queue}

    while queue:
        job = queue.pop(0)

        if time < job.arrival_time:
            time = job.arrival_time

        run_time = min(remaining[job.job_id], quantum)
        start = time
        finish = time + run_time
        result.append((job, start, finish))
        time = finish
        remaining[job.job_id] -= run_time

        if remaining[job.job_id] > 0:
            queue.append(job)

    return result