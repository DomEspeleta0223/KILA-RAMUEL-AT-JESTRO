from datetime import datetime
from service import focal_services
from exceptions import ExceptionDict

exc = ExceptionDict
focal_request_list = []
task_list = []

# *Focal Account Repositories
def create_focal_account(account_data: dict) -> dict:
    focal_request_list.append(account_data)
    return account_data.copy()

def get_focals_in_waiting_list():
    return focal_request_list.copy() if focal_request_list else None

def get_focal_account_in_waiting_list_by_id(user_id: str) -> dict:
    
    return next((
        acc.copy() 
        for acc in get_focals_in_waiting_list()
        if acc["user_id"] == user_id
    ), None)

def get_focal_account_in_waiting_list_by_section(section: str) -> list:
    account_data = [
        acc
        for acc in get_focals_in_waiting_list()
        if acc["designation_section"] == section
    ]
    return account_data if account_data else None

def delete_focal_account(account):
    focal_request_list.remove(account)
    return account.copy()

# *Task Repositories
def create_task(task_info: dict) -> dict:
    task_list.append(task_info)
    return task_info

def get_all_task() -> list:
    return focal_services.updated_compliance_status()

def get_task_by_id(task_id: str):
    return next((
        task
        for task in task_list
        if task["task_id"] == task_id
    ), None)

def get_updated_task_by_id(task_id: str) -> dict:
    return next((
        task
        for task in get_all_task()
        if task["task_id"] == task_id
    ), None)

def delete_task(task: dict):
    task_list.remove(task)
    return task if task else None

# *Comment Repositories
def append_comment_to_task(comment: dict, task: dict):
    task["comments"].append(comment)
    return comment if comment else None

def get_comment_by_id(comment_id: str):
    tasks = get_all_task()
    return next((
        comment
        for task in tasks
        for comment in task.get("comments")
        if comment["comment_id"] == comment_id
    ), None)

def get_assigned_by_id(school_id: str):
    return next ((
        account
        for task in get_all_task()
        for account in task.get("accounts_required")
        if account["school_id"] == school_id
    ), None)

def get_task_by_comment_id(comment_id: str):
    return next((
        task
        for task in get_all_task()
        for comment in task.get("comments")
        if comment["comment_id"] == comment_id
    ), None)

def delete_comment(comment_id: str):
    task = get_task_by_comment_id(comment_id)
    if not task:
        return False
    comment = get_comment_by_id(comment_id)
    if not comment:
        return None
    task_comments = task.get("comments")
    if comment in task_comments:
        task_comments.remove(comment)
    return comment

def get_task_by_focal_and_task_id(focal_id: str, task_id: str):
    return next((
        task 
        for task in get_all_task() 
        if task["task_id"] == task_id and task["creator_id"] == focal_id
    ), None)
