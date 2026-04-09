import random
from models.job import AIJob


def generate_jobs(n):
    jobs = []

    for i in range(n):
        job_type = random.choice(["Inference", "Training"])

        if job_type == "Inference":
            burst = random.randint(1, 5)
            priority = random.randint(1, 2)
            cpu = random.randint(1, 2)
            gpu = random.randint(0, 1)
            mem = random.randint(2, 8)
        else:
            burst = random.randint(8, 20)
            priority = random.randint(3, 5)
            cpu = random.randint(2, 6)
            gpu = random.randint(1, 2)
            mem = random.randint(8, 24)

        jobs.append(AIJob(
            job_id=f"J{i+1}",
            job_type=job_type,
            arrival_time=random.randint(0, 10),
            burst_time=burst,
            priority=priority,
            cpu_req=cpu,
            gpu_req=gpu,
            memory_req=mem
        ))

    return jobs    