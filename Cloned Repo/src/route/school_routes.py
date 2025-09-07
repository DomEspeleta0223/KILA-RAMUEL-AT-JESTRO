from fastapi import APIRouter, status
from schema import school_schemas
from service import school_services, focal_services
from repository import focal_repositories, admin_repositories, school_repositories
from exceptions import ExceptionRaised, ExceptionDict

exc = ExceptionDict()

router = APIRouter(
    prefix="/school",
    tags=["School"]
)

# GET task by id
@router.get("/task/{task_id}", status_code=status.HTTP_200_OK)
def get_task_by_id(task_id: str) -> dict:
    task_info = focal_repositories.get_updated_task_by_id(task_id)

    if task_info is None:
        raise exc.get("NoTaskFound") 
    
    #filter logic here
    task_visible_info = focal_services.get_task_visible_info(task_info)

    if not task_visible_info:
        raise ExceptionRaised()
    
    return {
        "message": task_visible_info["task_id"],
        "data": task_visible_info
    }

# GET SCHOOL ACCOUNT BY ID ITO YUN RAMUEL 
@router.get("/specific/verified/account/{user_id}", status_code=status.HTTP_200_OK)
def get_school_by_id(user_id: str) -> dict:
    account_info = admin_repositories.get_school_account_by_id(user_id)

    if account_info is None:
        raise exc.get("NoTaskFound") 

    return {
        "message": f"{account_info['task_id']}",
        "data": account_info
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
@router.post("/account/request", status_code=status.HTTP_201_CREATED)
def create_school_account_request(
    local_school_account_request: school_schemas.SchoolAccountRegistrationSchema): 
    
    account_request = school_services.create_school_account_request(local_school_account_request)

    if not account_request:
        raise ExceptionRaised()
    
    school_repositories.create_school_request(account_request)
    return {
        "message": "Waiting for admin verification",
        "data": account_request
    }

# POST LOGIN
# !Change to GET if problems are encountered
@router.post("/account/login")
async def login_school_account(login_data: school_schemas.SchoolAccountLoginSchema):
    account = school_services.login_school_account(login_data.email, login_data.password)
    
    # invalid email
    if account is None:
        raise ExceptionDict()
        # raise exc.get("AccountNotFound")
    
    # invalid password
    if account is False:
        raise exc.get("InvalidCredentials")
    return {
        "message": "Login successful",
        "data": account
    }
    
# POST COMMENT
@router.post("/comment", status_code=status.HTTP_201_CREATED)
def create_comment(comment_info: school_schemas.SchoolCreateComment):
    
    account_assigned = focal_repositories.get_assigned_by_id(comment_info.school_id)

    if account_assigned is None:
        exc.get("AccountNotFound")

    school_commenter = admin_repositories.get_school_account_by_id(comment_info.school_id)

    if not school_commenter:
        raise exc.get("AccountNotFound")

    specific_task = focal_repositories.get_updated_task_by_id(comment_info.task_id)

    if not specific_task:
        raise exc.get("NoTaskFound")
    
    comment_info = school_services.create_new_comment(comment_info.message, school_commenter, specific_task)

    if comment_info is None:
        raise exc.get("CommentCreationFailed")

    created_comment = focal_repositories.append_comment_to_task(comment_info, specific_task)

    if created_comment is None:
        raise ExceptionRaised()
        
    return {
        "message": "New comment",
        "data": created_comment
    }
    
# UPDATE SCHOOL ACCOUNT
@router.put("/account/update/{user_id}") 
def update_school_account(
    user_id: str,
    updated_data: school_schemas.SchoolAccountUpdateSchema
):
    updated_data = updated_data.model_dump(exclude_unset=True)

    account = admin_repositories.get_school_account_by_id(user_id)
    if account is None:
        raise exc.get("AccountNotFound")
    
    updates = school_services.update_school_account(updated_data)
    
    if updates is None:
        raise exc.get("UpdateFailed")
    
    updated_account = admin_repositories.update_school_account(account["user_id"], updates)
    school_services.update_global_credentials(updated_account)

    return {
        "message": "School account updated successfully",
        "updated_data": updated_account
    }

# UPDATE AVATER
@router.put("/account/avatar/{user_id}", status_code=status.HTTP_200_OK)
def update_school_avatar(user_id: str, avatar: str):

    account = admin_repositories.get_school_account_by_id(user_id) 

    if not account:
        raise exc.get("AccountNotFound")
    
    admin_repositories.update_avatar_for_account(user_id, avatar)
    
    return {
        "message": "School avatar updated successfully",
        "updated_data": account
    }
    
# UPDATE TASK REMARKS
@router.put("/task/{task_id}/status", status_code=status.HTTP_200_OK)
def update_task_remark(
    credentials: school_schemas.UpdateRemarks,
    status: str
    ) ->dict:
  
    task_info = focal_repositories.get_task_by_id(credentials.task_id)
    if task_info is None:
        raise exc.get("NoTaskFound")
    
    updated_data = school_services.update_remarks(credentials.school_id, status, task_info)
    if updated_data is None:
        raise ExceptionRaised()
    
    return {
        "message": f"Account {updated_data["school_id"]} has updated their remarks",
        "data": updated_data
    }

# DELETE COMMENT
@router.delete("/comment/{comment_id}", status_code=status.HTTP_200_OK)
def delete_comment(comment_id: str) -> dict:
    deleted_comment = focal_repositories.delete_comment(comment_id)
    if deleted_comment is None:
        raise exc.get("NoCommentFound")
    return {
        "message": f"Comment {deleted_comment['comment_id']} has been removed",
        "data": deleted_comment
    }

    

    

