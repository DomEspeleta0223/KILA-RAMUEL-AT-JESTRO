school_requests_list = []

def create_school_request(account_data: dict):
    school_requests_list.append(account_data)
    return account_data.copy()

def get_schools_in_req_list():
    return school_requests_list.copy() if school_requests_list else None

def get_schools_by_school_name(school_name: str):
    account_data = [
        acc.copy() 
        for acc in school_requests_list
        if acc["school_name"] == school_name
    ]
    return account_data if account_data else None

def get_school_by_id(user_id: str):
    return next((
        acc.copy() 
        for acc in school_requests_list
        if acc["user_id"] == user_id
    ), None)

def delete_school_account(account):
    """Account request termination"""
    school_requests_list.remove(account)
    return account.copy()