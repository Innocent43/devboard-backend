from dataclasses import dataclass



@dataclass
class Application:
    id: int
    user_id: int
    job_id: int
    status: str
    
