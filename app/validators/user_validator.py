from app.errors.exception import ValidationError
def validate_user(name: str, email: str) -> None:
    if not name.strip():
        raise ValidationError("Name cannot be empty")
    if "@" not in email:
        raise ValidationError("Invalid email")

    