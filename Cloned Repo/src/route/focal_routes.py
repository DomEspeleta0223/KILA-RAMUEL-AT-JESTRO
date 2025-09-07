from fastapi import APIRouter, status
from repository import admin_repositories, focal_repositories
from schema import focal_schemas
from service import focal_services, admin_services
from exceptions import ExceptionRaised, ExceptionDict

exc = ExceptionDict()
router = APIRouter(prefix="/focal", tags=["Focal"])

# GET school accounts by school
@router.get("/school-account/{school_name}", status_code=status.HTTP_200_OK)
async def get_school_accounts_by_school(school_name: str):
    accounts = admin_repositories.get_school_accounts_by_school_name(school_name)

    if accounts is None:
        raise exc.get("SchoolNotFound")
    
    return {
        "message": "List of registered school accounts",
        "data": accounts
    }

# GET FOCAL ACCOUNT BY ID ITO YUN RAMUEL 
@router.get("/specific/verified/account/{user_id}", status_code=status.HTTP_200_OK)
def get_focal_by_id(user_id: str) -> dict:
    account_info = admin_repositories.get_focal_account_by_id(user_id)

    if account_info is None:
        raise exc.get("NoTaskFound") 

    return {
        "message": f"{account_info['task_id']}",
        "data": account_info
    }

# GET all task
@router.get("/all-tasks", status_code=status.HTTP_200_OK)
def get_all_task() -> dict:
    all_task = focal_repositories.get_all_task()

    if not all_task:
        raise exc.get("RetrievingTasksFailed")
    
    return {
        "message": "List of all existing task",
        "data": all_task
    }

# GET task by focal
@router.get("/{user_id}/tasks", status_code=status.HTTP_200_OK)
def get_tasks_per_focal(user_id: str) -> dict:
    focal_info = admin_repositories.get_focal_account_by_id(user_id)

    if focal_info is None:
        raise exc.get("AccountNotFound")
    
    specific_focal_tasks = focal_services.get_tasks_per_focal(focal_info["user_id"])
    
    if specific_focal_tasks is None:
        raise exc.get("NoTaskFound")
    
    return {
        "message": f"{user_id}",
        "data": specific_focal_tasks
    }

# GET task by id
@router.get("/task/{task_id}", status_code=status.HTTP_200_OK)
def get_task_by_id(task_id: str) -> dict:
    task_info = focal_repositories.get_updated_task_by_id(task_id)

    if task_info is None:
        raise exc.get("NoTaskFound") 

    return {
        "message": f"{task_info['task_id']}",
        "data": task_info
    }

# GET comment by id
@router.get("/comment/{comment_id}", status_code=status.HTTP_200_OK)
def get_comment_by_id(comment_id: str) -> dict:
    comment_info = focal_repositories.get_comment_by_id(comment_id)
    
    if comment_info is None:
        raise exc.get("NoCommentFound")
    
    return {
        "message": f"Comment {comment_info['comment_id']} found",
        "data": comment_info
    }

# POST account request
@router.post("/account/registration", status_code=status.HTTP_201_CREATED)
def create_focal_account_request(focal_account_data: focal_schemas.FocalAccountRegistrationSchema):
    account_request = focal_services.create_focal_account_request(focal_account_data)

    if not account_request:
        raise exc.get("AccountRegistrationFailed")
    
    create_request = focal_repositories.create_focal_account(account_request)

    if not create_request:
        raise ExceptionRaised()
    
    return {
        "message": "New focal account registered",
        "data": account_request
    }

# POST LOGIN
# !change to GET if problems occur
@router.post("/account/login")
async def login_focal_account(login_data: focal_schemas.FocalAccountLoginSchema):
    account = focal_services.login_focal_account(login_data.email, login_data.password)

    if account is None:
        raise exc.get("AccountNotVerified")
    if account is False:
        raise exc.get("InvalidCredentials")
    
    return {
        "message": "Login successful",
        "data": account
    }

# POST task
@router.post("/task/new-task", status_code=status.HTTP_201_CREATED)
def create_new_task(task_data: focal_schemas.CreateTask):
    focal_info = admin_repositories.get_focal_account_by_id(task_data.creator_id)

    if focal_info is None:
        raise exc.get("AccountNotFound")
    
    if task_data.schools_required and task_data.schools_required != ["string"]:
        schools_assigned = focal_services.get_schools_assigned(task_data.schools_required)

        if schools_assigned is None:
            raise exc.get("SchoolNotFound")
        accounts_assigned_status = focal_services.account_assigned_status(schools_assigned)
        
    elif task_data.accounts_required and task_data.accounts_required != ["string"]:
        accounts_assigned_status = focal_services.account_assigned_status(task_data.accounts_required)
        
    if accounts_assigned_status is None:
        raise exc.get("AccountNotFound")
    
    create_task = focal_services.create_new_task(focal_info, task_data, accounts_assigned_status)
    
    if create_task is None:
        raise ExceptionRaised
    
    created_task = focal_repositories.create_task(create_task)
    
    if not created_task:
        raise ExceptionRaised
    
    return {
        "message": "New task has been created",
        "data": created_task
    }

# POST comment
@router.post("/comment", status_code=status.HTTP_201_CREATED)
def create_comment(comment_info: focal_schemas.CreateComment):
    specific_task = focal_repositories.get_task_by_focal_and_task_id(comment_info.focal_id, comment_info.task_id)
    
    if specific_task is None:
        raise exc.get("AccountNotFound")

    comment_info = focal_services.create_new_comment(comment_info.message, specific_task)
    
    if not comment_info:
        raise exc.get("CommentCreationFailed")
    
    created_comment = focal_repositories.append_comment_to_task(comment_info, specific_task)

    if created_comment is None:
        raise ExceptionRaised()

    return {
        "message": "New comment",
        "data": created_comment
    }

# UPDATE ACCOUNT INFO
@router.put("/account/update/{user_id}") 
def update_focal_account(
    user_id: str,
    updated_data: focal_schemas.FocalAccountUpdateSchema
):
    updated_data = updated_data.model_dump(exclude_unset=True)
    account = admin_repositories.get_focal_account_by_id(user_id)
    if account is None:
        raise exc.get("AccountNotFound")
    
    updates = focal_services.update_focal_account(updated_data)
    
    if updates is None:
        raise exc.get("UpdateFailed")
    
    updated_account = admin_repositories.update_focal_account(account["user_id"], updates)
    focal_services.update_global_credentials(updated_account)

    return {
        "message": "School account updated successfully",
        "updated_data": updated_account
    }

# UPDATE avatar
@router.put("/account/avatar/{user_id}", status_code=status.HTTP_200_OK)
def update_focal_avatar(user_id: str, avatar: str):
    account = admin_repositories.get_focal_account_by_id(user_id)

    if not account:
        raise exc.get("AccountNotFound")
    
    updated_account = admin_repositories.update_avatar_for_focal_account(user_id, avatar)

    if updated_account is None:
        raise exc.get("TaskUpdateFailed")
    
    return {
        "message": "Focal avatar updated successfully",
        "updated_data": updated_account
    }

# UPDATE task
@router.put("/task/{task_id}/update", status_code=status.HTTP_200_OK)
def update_task(task_id: str, update_task: focal_schemas.UpdateTask) -> dict:
    get_task = focal_repositories.get_task_by_id(task_id)
    
    if get_task is None:
        raise exc.get("NoTaskFound")
    
    updated_task = focal_services.update_task(get_task, update_task.model_dump(exclude_unset=True))
    
    if updated_task is None:
        raise ExceptionRaised()
    
    return {
        "message": f"{task_id} has been updated",
        "data": updated_task
    }

# DELETE task
@router.delete("/task/delete{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: str) -> dict:
    get_task = focal_repositories.get_updated_task_by_id(task_id)
    
    if get_task is None:
        raise exc.get("NoTaskFound")
    
    deleted_task = focal_repositories.delete_task(get_task)
    
    if deleted_task is None:
        raise ExceptionRaised
    
    return {
        "message": f"{get_task['task_id']} has been deleted",
        "data": deleted_task
    }

# DELETE comment
@router.delete("/comment/{comment_id}", status_code=status.HTTP_200_OK)
def delete_comment(comment_id: str) -> dict:
    deleted_comment = focal_repositories.delete_comment(comment_id)
    
    if deleted_comment is False:
        raise exc.get("NoCommentFound")
    
    elif deleted_comment is None:
        raise exc.get("NoTaskFound")
    
    return {
        "message": f"Comment {deleted_comment['comment_id']} has been removed",
        "data": deleted_comment
    }
