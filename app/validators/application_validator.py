from app.errors.exception import ValidationError
ALLOWED_STATUS = {
    "pending",
    "reviewed",
    "accepted",
    "rejected"
}

def validate_application(status: str) -> None:
    if status not in ALLOWED_STATUS:
        raise ValidationError(f"Invalid application status {status}")