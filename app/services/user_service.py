from app.models.user import User
from app.storage.data import users,applications
from app.validators.user_validator import validate_user
from app.errors.exception import NotFoundError,ValidationError

def create_user(name: str, email: str) -> User:
    validate_user(name,email)
        
    User_id = len(users) + 1

    user = User(id= User_id, name=name, email=email)
    users.append(user)
    return user

def get_user(user_id: int) -> User:
    for user in users:
        if user.id == user_id:
            return user
    raise NotFoundError(
        f"user {user_id} does not exist"
    )

def get_users() -> list[User]:
    return users

def update_user(user_id: int, name: str | None = None,email: str | None = None) -> User:
    user = get_user(user_id)
    if name is not None:
        validate_user(name,user.email)
    if email is not None:
        validate_user(user.name if name is None else name, email)
    if name is not None:
        user.name = name
    if email is not None:
        user.email = email
    return user

def delete_user(user_id: int) -> None:
    user = get_user(user_id)

    for application in applications:
        if application.user_id == user_id:
            raise ValidationError(f"user {user_id} has application")

    users.remove(user)
    