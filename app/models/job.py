from dataclasses import dataclass

@dataclass
class Job:
    id: int
    title: str
    company: str
    description: str
    location: str