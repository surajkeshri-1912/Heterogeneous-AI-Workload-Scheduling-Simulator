from dataclasses import dataclass

@dataclass
class AIJob:
    job_id: str
    job_type: str
    arrival_time: int
    burst_time: int
    priority: int
    cpu_req: int
    gpu_req: int
    memory_req: int