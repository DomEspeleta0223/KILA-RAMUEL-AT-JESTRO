from datetime import datetime, timedelta
from passlib.context import CryptContext
from exceptions import ExceptionDict
from schema import focal_schemas
from repository import focal_repositories, admin_repositories

exc = ExceptionDict
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ID counters
_id_counter = 1
_task_id_counter = 1
_comment_id_counter = 1

def focal_id_gen() -> str:
    global _id_counter
    user_id = f"FOCAL-{_id_counter:04d}"
    _id_counter += 1
    return user_id

def task_id_gen() -> str:
    global _task_id_counter
    task_id = f"TASK-{_task_id_counter:04d}"
    _task_id_counter += 1
    return task_id

def comment_id_gen() -> str:
    global _comment_id_counter
    comment_id = f"COMMENT-{_comment_id_counter:04d}"
    _comment_id_counter += 1
    return comment_id

# *Account services
def create_focal_account_request(focal_account_data):
    user_id = focal_id_gen()
    hashed_password = pwd_context.hash(focal_account_data.password)

    account_data = {
        "user_id": user_id,
        "last_name": focal_account_data.last_name,
        "first_name": focal_account_data.first_name,
        "middle_name": focal_account_data.middle_name,
        "full_name": focal_account_data.full_name,
        "office": focal_account_data.office,
        "section_designation": focal_account_data.section_designation,
        "email": focal_account_data.email,
        "contact_number": focal_account_data.contact_number,
        "password": hashed_password,
        "registration_date": datetime.now(),
    }
    return account_data if account_data else None

def login_focal_account(email: str, password: str):
    account = admin_repositories.get_focal_account_by_email(email)
    if account is None:
        return None
    if not pwd_context.verify(password, account["password"]):
        return False 
    
    return account

def update_focal_account(updated_data: dict):
    update = {
        key: value
        for key, value in updated_data.items()
        if value is not None
    }
    return update if update else None

def update_global_credentials(account: dict):
    tasks = focal_repositories.get_all_task()
    
    for task in tasks:
        if task["creator_id"] == account["user_id"]:
            task["creator_name"] = account["full_name"]

        for comment in task["comments"]:
            if (comment["user_id"] == account["user_id"]):  
                comment["name"] = account["full_name"]
                
    return None

def delete_focal_account_request(user_id: str):
    account = focal_repositories.get_focal_account_in_waiting_list_by_id(user_id)
    return account

# *Task services
def create_new_task(focal_data: dict, task_data: dict, accounts_assigned_status: list):
    task_id = task_id_gen()
    comments_list = []
    
    task_info = {
        "task_id": task_id,
        "creator_id": focal_data["user_id"],
        "creator_name": focal_data["full_name"],
        "office": focal_data["office"],
        "section": focal_data["section_designation"],
        "creation_date": datetime.now(),
        "modified_date": "None",
        "title": task_data.title,
        "description": task_data.description,
        "deadline": task_data.deadline_obj,
        "task_status": task_data.task_status,
        "task_status_message": task_data.task_status_message,
        "schools_required": task_data.schools_required,
        "accounts_required": accounts_assigned_status,
        "link": task_data.link,
        "comments": comments_list
    }
    
    return task_info

def get_schools_assigned(schools_required: list):
    accounts_assigned_from_school = []
    
    for school_name in schools_required:
        school_accounts = [
            account["user_id"]
            for account in admin_repositories.verified_school_accounts
            if account["school_name"] == school_name
        ]
        
        if not school_accounts:
            return None
        
        accounts_assigned_from_school.extend(school_accounts)
        
    return accounts_assigned_from_school

def account_assigned_status(accounts_required: list) -> list:
    accounts_assigned_list = []
    
    for school_id in accounts_required:
        school_found = False
        
        for school_account in admin_repositories.verified_school_accounts:
            if school_id == school_account["user_id"]:
                account_status = {
                    "school_id": school_id,
                    "account_name": school_account["full_name"],
                    "school": school_account["school_name"],
                    "link": "None",
                    "status": "INCOMPLETE",
                    "remarks": "ASSIGNED"
                }
                accounts_assigned_list.append(account_status)
                school_found = True
                break
            
        if not school_found:
            return None
            
    return accounts_assigned_list

def get_tasks_per_focal(user_id: str) -> list:
    tasks = focal_repositories.get_all_task()
    all_task = [
        task
        for task in tasks
        if user_id == task["creator_id"]
    ]
    return all_task if all_task else None

# *Add values here depending on school need
def get_task_visible_info(task_info: dict) -> dict:
    school_visible_task_info = {
        "task_id": task_info["task_id"],
        "creator_id": task_info["creator_id"],
        "creator_name": task_info["creator_name"],
        "office": task_info["office"],
        "section": task_info["section"],
        "creation_date": task_info["creation_date"],
        "modified_date": task_info["modified_date"],
        "title": task_info["title"],
        "description": task_info["description"],
        "deadline": task_info["deadline"],
        "link": task_info["link"]
    }
    return school_visible_task_info

def update_task(task_info: dict, update_task: dict) -> dict:
    if "accounts_required" in update_task:
        task_info["accounts_required"] = account_assigned_status(update_task["accounts_required"]) or []

    if "deadline" in update_task:
        task_info["deadline"] = datetime.strptime(update_task["deadline"], "%Y-%m-%d %H:%M")

    task_info["modified_date"] = datetime.now()

    for key, value in update_task.items():
        if key not in ["accounts_required", "deadline"] and value is not None:
            task_info[key] = value

    return task_info

#*Task status checker
def updated_task_status():
    tasks = focal_repositories.task_list
    current_time = datetime.now()

    status = {
        "ONGOING": "ONGOING",
        "INCOMPLETE": "INCOMPLETE",
        "COMPLETE": "COMPLETE",
    }

    status_notifs = {
        "one_week_before": "Task deadline is in one week",
        "three_days_before": "Task deadline is in three days",
        "today": "Task deadline is today",
        "past_due": "Task is past its deadline",
        "ongoing": "Task is ongoing"
    }
    
    for task in tasks:
        task_schem = focal_schemas.CreateTask(**task)
        compliance_status = True

        for account in task.get("accounts_required", []):
            if account["status"] == status["INCOMPLETE"]:
                compliance_status = False
                break

        if compliance_status:
            task["task_status"] = status["COMPLETE"]
        else:
            task["task_status"] = status["INCOMPLETE"]

        diff = task_schem.deadline_obj - current_time

        if timedelta(days=3) < diff <= timedelta(days=7):
            task["task_status_message"] = status_notifs["one_week_before"]
        elif timedelta(days=1) < diff <= timedelta(days=3):
            task["task_status_message"] = status_notifs["three_days_before"]
        elif timedelta(hours=0) < diff <= timedelta(hours=24):
            task["task_status_message"] = status_notifs["today"]
        elif diff <= timedelta(hours=0):
            task["task_status_message"] = status_notifs["past_due"]
        else:
            task["task_status_message"] = status_notifs["ongoing"]
    
    return tasks

# *Compliance checker
def updated_compliance_status():
    now = datetime.now()
    tasks = updated_task_status()

    for task in tasks:
        for account in task["accounts_required"]:
            if isinstance (task["deadline"], str):
                task["deadline"] = datetime.strptime(task["deadline"], "%Y-%m-%d %H:%M:%S")
                
            if (task["deadline"] < now) and (account["status"] == "INCOMPLETE"):
                account["remarks"] = "MISSING"
                
    return tasks

""" Comment services """
def create_new_comment(comment_message, commented_task: dict):
    comment_id = comment_id_gen()

    comment_info = {
        "comment_id": comment_id,
        "user_id": commented_task["creator_id"],
        "name": commented_task["creator_name"],
        "task_id": commented_task["task_id"],
        "message": comment_message,
        "office": commented_task["office"],
        "comment_time": datetime.now()
    }
    return comment_info if comment_info else None

