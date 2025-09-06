from repository import admin_repositories, school_repositories, focal_repositories
from exceptions import ExceptionRaised, ExceptionDict
from passlib.context import CryptContext

exc = ExceptionDict()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def login_account(email: str, password: str):
    account = admin_repositories.get_admin_account_by_email(email)

    if not account:
        return exc.get("AccountNotFound")
    
    if account and pwd_context.verify(password, account["password"]):
        return {
            key: value
            for key, value in account.items()
            if key != "password"
        }  # Won't return password
    
    return None

def to_verify(user_id: str):
    account = school_repositories.get_school_by_id(user_id)

    if account:
        school_repositories.delete_school_account(account)
        return admin_repositories.add_verified_school(account)

    if account is None:
        account = focal_repositories.get_focal_account_in_waiting_list_by_id(user_id)
        focal_repositories.delete_focal_account(account)
        return admin_repositories.add_verified_focal(account)
    
    else:
        raise ExceptionRaised()
    
def to_delete(user_id: str):
    account = school_repositories.get_school_by_id(user_id)

    if account:
        school_repositories.delete_school_account(account)
        return account

    if account is None:
        account = focal_repositories.get_focal_account_in_waiting_list_by_id(user_id)
        focal_repositories.delete_focal_account(account)
        return account
    
    else:
        raise ExceptionRaised()
    
def to_delete_verified(user_id: str):
    account = admin_repositories.get_school_account_by_id(user_id)

    if account:
        admin_repositories.delete_verified_school_account(account)
        return account

    if account is None:
        account = admin_repositories.get_focal_account_by_id(user_id)
        admin_repositories.delete_verified_focal_account(account)
        return account
    
    else:
        raise ExceptionRaised()

def delete_school_account(user_id: str):
    account = admin_repositories.get_school_account_by_id(user_id)
    return account

def delete_focal_account(user_id: str):
    account = admin_repositories.get_focal_account_by_id(user_id)
    return account

    