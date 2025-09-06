from datetime import datetime
from passlib.context import CryptContext
from repository import school_repositories, focal_repositories, admin_repositories
from exceptions import ExceptionDict
from service import focal_services

exc = ExceptionDict()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ID generator
_id_counter = 1

def school_id_gen():
    global _id_counter
    user_id = f"SCHOOL-{_id_counter:04d}"
    _id_counter += 1
    return user_id

def create_school_account_request(local_school_req_data):
    user_id = school_id_gen()
    hashed_password = pwd_context.hash(local_school_req_data.password)

    account_data = {
        "user_id": user_id,
        "last_name": local_school_req_data.last_name,
        "first_name": local_school_req_data.first_name,
        "middle_name": local_school_req_data.middle_name,
        "full_name": local_school_req_data.full_name,
        "school_name": local_school_req_data.school_name,
        "school_address": local_school_req_data.school_address,
        "position": local_school_req_data.position,
        "email": local_school_req_data.email,
        "contact_number": local_school_req_data.contact_number,
        "password": hashed_password,
        "registration_date": datetime.now(),
        "active": True,
        "avatar": None,
    }
    return account_data

def login_school_account(email: str, password: str):
    account = admin_repositories.get_school_accounts_in_verified_list_by_email(email)
    
    if not account:
        return None
        
    if not pwd_context.verify(password, account["password"]):
        return False
        
    return account

def update_school_account(updated_data: dict):
    update = {
        key: value
        for key, value in updated_data.items()
        if value is not None
    }

    return update if update else None

def delete_school_request(user_id: str):
    account = school_repositories.get_school_by_id(user_id)
    return school_repositories.delete_school_account(account)

def update_remarks(school_id: str, status: str, task_info: dict) -> dict:
    assigned_accounts = task_info["accounts_required"]
    school_found = False
    
    for account in assigned_accounts:

        if school_id == account["school_id"]:
            account["status"] = status
            account["status_updated_at"] = datetime.now()
            school_found = True
        
            if account["status_updated_at"] < task_info["deadline"]:
                account["remarks"] = "TURNED IN ON TIME"
            
            elif account["status_updated_at"] >= task_info["deadline"]:
                account["remarks"] = "TURNED IN LATE"
                
    if not school_found:
        return None
        
    return account

def create_new_comment(comment, commenter: dict, task: dict):
    comment_id = focal_services.comment_id_gen()
    comment_info = {
        "comment_id": comment_id,
        "user_id": commenter["user_id"],
        "name": commenter["full_name"],
        "task_id": task["task_id"],
        "message": comment,
        "school_name": commenter["school_name"],
        "position": commenter["position"],
        "comment_time": datetime.now()
    }

    return comment_info if comment_info else None

def update_global_credentials(account: dict):
    tasks = focal_repositories.get_all_task()
    
    for task in tasks:
        for comment in task["comments"]:
            if (comment["user_id"] == account["user_id"]):  
                comment["name"] = account["full_name"]
        
        for acc in task.get("accounts_required", []):
            if acc["school_id"] == account["user_id"]:
                acc["account_name"] = account["full_name"]
    
    return None
