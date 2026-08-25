from app.errors.exception import ValidationError,NotFoundError
def handle_validation_error(error: ValidationError) -> None:
    print(f"Validation error: {error}")


def handle_not_found_error(error: NotFoundError) -> None:
    print(f"Not Found: {error}")

def handle_error(error: Exception) ->None:
    if isinstance(error,ValidationError):
        handle_validation_error(error)
    elif isinstance(error, NotFoundError):
        handle_not_found_error(error)
    else:
        print(f"Unexpected error {error}")