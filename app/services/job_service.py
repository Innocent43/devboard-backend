from app.models.job import Job
from app.storage.data import jobs,applications
from app.validators.job_validator import validate_job
from app.errors.exception import NotFoundError,ValidationError

def create_job(title: str,company: str, description: str, location: str) -> Job:
    validate_job(title,company,description,location)
    
    job_id = len(jobs) + 1
    job = Job(id=job_id, title=title, company=company, description=description, location=location)
    jobs.append(job)
    return job

def get_job(job_id: int) -> Job:
    for job in jobs:
        if job.id == job_id:
            return job
    raise NotFoundError(f"Job {job_id} does not exist")


def get_jobs() -> list[Job]:
    return jobs

def update_job(job_id: int,title: str | None = None, company: str | None = None, description: str | None = None, location: str | None = None) -> Job:
    job = get_job(job_id)
    new_title = job.title if title is None else title
    new_company = job.company if company is None else company
    new_description = job.description if description is None else description
    new_location = job.location if location is None else location
    validate_job(new_title,new_company,new_description,new_location)
    job.title = new_title
    job.company = new_company
    job.description = new_description
    job.location = new_location
    return job

def delete_job(job_id: int) -> None:
    job = get_job(job_id)
    for application in applications:
        if application.job_id == job_id:
            raise ValidationError(f"Job {job_id} has applications")
    jobs.remove(job)
    

