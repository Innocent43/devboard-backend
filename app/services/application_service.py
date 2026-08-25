from app.models.application import Application
from app.services.job_service import get_job
from app.services.user_service import get_user
from app.storage.data import applications
from app.validators.application_validator import validate_application
from app.errors.exception import NotFoundError

def create_application(user_id: int, job_id: int) -> Application:
    user = get_user(user_id)
    job = get_job(job_id)

    application_id = len(applications) + 1
    application = Application(id=application_id, user_id=user.id, job_id=job.id,status="pending")
    applications.append(application)
    return application

def get_application(application_id: int) -> Application:
    for application in applications:
        if application.id == application_id:
            return application
    raise NotFoundError(f"Application {application_id} not found") 

def get_applications() -> list[Application]:
    return applications

def update_application(application_id: int, status: str) -> Application:
    application = get_application(application_id)

    validate_application(status)
    application.status = status
    return application

def delete_application(application_id: int) -> None:
    application = get_application(application_id)
    applications.remove(application)
    

