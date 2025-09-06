from passlib.context import CryptContext
from util import OfficeEnum
from repository import school_repositories, focal_repositories
from exceptions import ExceptionRaised
from schema import school_schemas

sgod_admin_pass = "admin"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# *Admin Accounts
fake_admin_account_db = [
    {
        "full_name": "Enriquez, Bayani M.",
        "office": OfficeEnum.SGOD.value,
        "email": "sirbayani@gmail.com",
        "password": pwd_context.hash(sgod_admin_pass),
        "avatar": None
    }
]

# *Verified Accounts Containers
verified_school_accounts = []

verified_focal_accounts = []

# *Admin Account Functions
def get_all_admin_accounts():
    return fake_admin_account_db.copy() if fake_admin_account_db else None

def get_admin_account_by_email(email: str):
    return next((
        acc
        for acc in fake_admin_account_db
        if acc["email"] == email
    ), None)

# *School Account Functions
def get_school_accounts_by_school_name(school_name: str):
    account_data = [
        acc.copy()
        for acc in verified_school_accounts
        if acc["school_name"] == school_name
    ]
    return account_data if account_data else None

def add_verified_school(account: dict):
    verified_school_accounts.append(account)
    return account

def get_school_verified():
    return verified_school_accounts.copy()

def get_school_account_by_id(user_id: str):
    return next((
        acc.copy()
        for acc in get_school_verified()
        if acc["user_id"] == user_id
    ), None)

def get_school_accounts_in_verified_list_by_email(email: str):
    return next((
        acc.copy()
        for acc in verified_school_accounts
        if acc["email"] == email
    ), None)

def update_school_account(user_id: str, updated_data: dict):
    for account in verified_school_accounts:
        if account["user_id"] == user_id:
            allowed_fields = {
                "last_name",
                "first_name",
                "middle_name",
                "email",
                "contact_number"
            }
            updates = {
                field: value
                for field, value in updated_data.items()
                if field in allowed_fields and value is not None
            }
            account.update(updates)

            middle_name = account.get("middle_name", "")
            middle_part = f" {middle_name}" if middle_name else ""
            account["full_name"] = f"{account['last_name']}, {account['first_name']}{middle_part}".strip()

            return account.copy()
    return None

def update_avatar_for_account(user_id: str, new_avatar):
    for account in verified_school_accounts:
        if account["user_id"] == user_id:
            account["avatar"] = new_avatar
            return account.copy()
    return None

def delete_verified_school_account(account):
    verified_school_accounts.remove(account)
    return account.copy()

# *Focal Account Functions
def get_focal_account_by_id(user_id: str):
    return next((
        acc
        for acc in get_focal_verified()
        if acc["user_id"] == user_id
    ), None)

def get_focal_account_by_email(email: str):
    return next((
        acc
        for acc in get_focal_verified()
        if acc["email"] == email
    ), None)

def add_verified_focal(account: dict):
    verified_focal_accounts.append(account)
    return account

def get_focal_verified():
    return verified_focal_accounts.copy()

def delete_verified_focal_account(account):
    verified_focal_accounts.remove(account)
    return account.copy()

def update_avatar_for_focal_account(user_id: str, new_avatar: str):
    for account in verified_focal_accounts:
        if account["user_id"] == user_id:
            account["avatar"] = new_avatar
            return account.copy()
    return None

def update_focal_account(user_id: str, updated_data: dict):
    for account in verified_focal_accounts:
        if account["user_id"] == user_id:
            allowed_fields = {
                "last_name",
                "first_name",
                "middle_name",
                "email",
                "contact_number"
            }
            updates = {
                field: value
                for field, value in updated_data.items()
                if field in allowed_fields and value is not None
            }
            account.update(updates)

            middle_name = account.get("middle_name", "")
            middle_part = f" {middle_name}" if middle_name else ""
            account["full_name"] = f"{account['last_name']}, {account['first_name']}{middle_part}".strip()

            return account
    return None

def update_designation(user_id: str, designation: str):
    for acc in verified_focal_accounts:
        if acc["user_id"] == user_id:
            acc["section_designation"] = designation
            return acc.copy()
    raise ExceptionRaised