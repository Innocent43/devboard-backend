from app.errors.exception import ValidationError
def validate_job(title: str,company: str,description: str,location: str) -> None:
    if not title.strip():
        raise ValidationError("Title cannot empty")
    if not company.strip():
        raise ValidationError("Company cannot be empty")
    if not description.strip():
        raise ValidationError("Job description cannot be empty")
    if not location.strip():
        raise ValidationError("Job location cannot be empty")
    