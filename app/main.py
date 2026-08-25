from app.models.user import User
from app.models.job import Job
from app.models.application import Application
from app.services.user_service import create_user,get_user,get_users,update_user,delete_user
from app.services.job_service import create_job,get_job,get_jobs,update_job,delete_job
from app.services.application_service import create_application,get_application,get_applications,update_application,delete_application
from app.validators.user_validator import validate_user
from app.validators.job_validator import validate_job
from app.validators.application_validator import validate_application
from app.errors.exception import ValidationError,NotFoundError
from app.errors.handlers import handle_validation_error,handle_not_found_error,handle_error

# validator
# print(validate_user("innocent","inno@gmail.com"))
# print(validate_user("innocent","innogmail.com"))
# print(validate_user(" innocent ","innogmail.com"))
# print(validate_user("  ","innogmail.com"))


User1 = create_user("Innocent","innocent@gmail.com")
# print(User1)
User2 = create_user("Jane","jane@gmail.com")
User3 = create_user("Chidi","chidi@example.com")
# print(User2)
# print(get_user(2))
# print(get_user(1))
all_users = get_users()
# for user in all_users:
#     print(user)

job1 = create_job(
    "Python Backend Developer",
    "Tech Company",
    "Build backend APIs with Python.",
    "Remote"
)

job2 = create_job(
    "Frontend Developer",
    "Web Company",
    "Build modern React applications.",
    "Lagos"
)

# update_job1 = update_job(job1.id,title="Mark History", company="Facebook", description="Meta stuff")
# print(create_application(User1.id,job1.id))

application1 = create_application(User2.id,job2.id)
print(application1)
updat_application = update_application(application1.id,"accepted")
print(updat_application)
# print(get_application(1))
# print(get_applications())
update_user2 = update_user(User2.id, name= "Mary Jane")
# print(update_user2)
# print(update_job1)
# all_jobs: list[Job] = get_jobs()
# print(delete_user(User1.id))
# print(delete_user(User2.id))
# print(delete_job(job2.id))
# print(delete_job(job1.id))
# print(delete_application(application1.id))

# for job in all_jobs:
#     print(job)


# print(job1)
# print(job2)

# print(get_job(1))



# User1 = User(1, "Innocent","innocent@example.com")
# print(User1)

# job1 = Job(1,"Python Backend Developer","Tech Company","Build APIs with Python","Remote")
# print(job1)
# application1 = Application(1, 1, 1, "pending")


# print(application1)
# validate users
# User4 = create_user("   ","innocent@gmail.com")
# User5 = create_user("Jenifer  ","innocent@gmail.com")
# print(User4)
# print(User5)

# print(validate_job( "Python Backend Developer",
#     "Tech Company",
#     "Build backend APIs with Python.",
#     ""))

# print(create_job( "Frontend Developer",
#     "Web Company",
#     "Build modern React applications.",
#     ""))
# print(validate_application("accepted"))
# print(validate_application("banand"))

updat_application2 = update_application(application1.id,"reviewed")
print(updat_application2)
# try:
#     User4 = create_user("  ","innocent5@gmail.com")
#     print(User4)
# except ValidationError as error:
#     print(error)

# try:
#     create_job4 = create_job(
#         "Frontend Dr",
#             "Web Company",
#             "Build modern React applications.",
#             ""
#     )
#     print(create_job4)
# except ValidationError as error:
#     print(error)

try:
    update_application4 = update_application(
        1,"acceptes"
    )
    print(update_application4)
except ValidationError as error:
    handle_validation_error(error)

# try:
#     user6 = get_user(1)
#     print(user6)
# except NotFoundError as error:
#     handle_not_found_error(error)

# try:
#     job7 = get_job(2)
#     print(job7)
# except NotFoundError as error:
#     handle_not_found_error(error)

# try:
#     get_application7 = get_application(1)
#     print(get_application7)
# except NotFoundError as error:
#     handle_not_found_error(error)
# try:
#     print(update_job(90))
# except NotFoundError as error:
#     handle_not_found_error(error)

# centralizing error
try:
    get_application7 = get_application(9)
    print(get_application7)
except Exception as error:
    handle_error(error)
try:
    print(update_job(1))
except Exception as error:
    handle_error(error)

try:
    user8= create_user("fjfhhf","hfhf@h")
    print(user8)
except Exception as error:
    handle_error(error)






