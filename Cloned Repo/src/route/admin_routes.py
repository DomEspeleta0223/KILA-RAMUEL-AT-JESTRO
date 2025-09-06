from fastapi import APIRouter, status
from repository import admin_repositories, focal_repositories, school_repositories
from schema import admin_schemas, focal_schemas
from service import admin_services, focal_services, school_services
from repository import focal_repositories, school_repositories
from exceptions import ExceptionDict, ExceptionRaised

exc = ExceptionDict()
router = APIRouter(
    prefix = "/admin",
    tags = ["Admin"]
)

# TODO: Connect to database
# TODO: Connect to client-side
# TODO: Deploy

# GET admin accounts
@router.get("/accounts", status_code=status.HTTP_200_OK)
async def get_admin_accounts():
    accounts = admin_repositories.get_all_admin_accounts()
    
    if accounts is None:
        raise exc.get("AccountNotFound")
    
    return {
        "message": "List of admin accounts",
        "data": accounts
    }

# POST LOGIN
@router.post("/login", status_code=status.HTTP_200_OK)
async def admin_login(credentials: admin_schemas.AdminLoginSchema):
    account = admin_services.login_account(credentials.email, credentials.password)

    return {
        "message": "Login successful",
        "data": account
    }

# GET focals by section
@router.get("/focal/accounts/section", status_code=status.HTTP_200_OK)
async def get_section_accounts(section: str):

    accounts = focal_repositories.get_focal_account_in_waiting_list_by_section(section)

    if accounts is None:
        raise exc.get("SectionNotFound")

    return accounts

# GET school accounts by school
@router.get("/school/accounts/schoolname", status_code=status.HTTP_200_OK)
async def get_schools_accounts_by_school(school: str):
    accounts = admin_repositories.get_school_accounts_by_school_name(school)

    if accounts is None:
        raise exc.get("SchoolNotFound")
    
    return accounts

# POST account verification
@router.post("/account/verification/user/{user_id}", status_code=status.HTTP_200_OK)
async def get_accounts_to_verify(user_id: str):

    to_verify = admin_services.to_verify(user_id)

    if not to_verify:
        return exc.get("AccountNotFound")
    
    return {
        "message": "A new account has been verified",
        "data": to_verify # verified account
    }

# GET school account request
@router.get("/school/account/request")
async def get_school_accounts():
    accounts = school_repositories.get_schools_in_req_list()

    if accounts is None:
        exc.get("SchoolNotFound")

    return {
        "message": "List of school accounts",
        "data": accounts
    }

# GET focal account request
@router.get("/focal/account/request")
async def get_focal_accounts():
    accounts = focal_repositories.get_focals_in_waiting_list()

    if accounts is None:
        exc.get("SchoolNotFound")
        
    return {
        "message": "List of focal accounts",
        "data": accounts
    }

# GET verified school account
@router.get("/school/verified/accounts", status_code=status.HTTP_200_OK)
async def get_all_verified_school_accounts():
    accounts = admin_repositories.get_school_verified()

    if not accounts:
        return ExceptionRaised()
    
    return {
        "message": "List of school verified accounts",
        "data": accounts
    }

# GET verified focal account
@router.get("/focal/verified/accounts", status_code=status.HTTP_200_OK)
async def get_all_verified_focal_accounts():
    accounts = admin_repositories.get_focal_verified()

    if not accounts:
        return ExceptionRaised()
    
    return {
        "message": "List of school verified accounts",
        "data": accounts
    }

# UPDATE focal designation
@router.put("/focal/designation/user/{user_id}", status_code=status.HTTP_200_OK)
async def update_focal_account(data: focal_schemas.FocalDesignationUpdateSchema):
    update_account = admin_repositories.update_designation(data.user_id, data.designation)

    if not update_account:
        raise exc.get("AccountNotFound")
    
    return{
        "message": "Focal account updated",
        "data": update_account
    }

# DELETE account request
@router.delete("/account/request-delete/user/{user_id}", status_code=status.HTTP_200_OK)
async def delete_specific_account_request(user_id: str):

    to_delete = admin_services.to_delete(user_id)

    if not to_delete:
        return exc.get("AccountNotFound")
    
    return {
        "message": "Account request has been deleted",
        "data": to_delete # verified account
    }

# DELETE verified account
@router.delete("/account/verified-delete/user/{user_id}", status_code=status.HTTP_200_OK)
async def delete_specific_verified_account(user_id: str):

    to_delete_verified = admin_services.to_delete_verified(user_id)

    if not to_delete_verified:
        return exc.get("AccountNotFound")
    
    return {
        "message": "Account has been terminated",
        "data": to_delete_verified # verified account
    }

# DELETE school account request
@router.delete("/school/request/delete/user", status_code=status.HTTP_200_OK)
async def delete_specific_school_account(user_id: str):
    account_to_delete = school_services.delete_school_request(user_id)
    
    if not account_to_delete:
        raise exc.get("AccountNotFound")
    
    delete_account = school_repositories.delete_school_account(account_to_delete)
    
    if not delete_account:
        raise ExceptionRaised()
    
    return {
        "message": "Account Deleted Successfully",
        "data": delete_account
    }

# DELETE focal account request
@router.delete("/focal/request/delete/user", status_code=status.HTTP_200_OK)
async def delete_specific_focal_account(user_id: str):
    account_to_delete = focal_services.delete_focal_account_request(user_id)
    
    if not account_to_delete:
        raise exc.get("AccountNotFound")
    
    delete_account = focal_repositories.delete_focal_account(account_to_delete)

    if not delete_account:
        raise ExceptionRaised()
        
    return {
        "message": "Account Deleted Successfully",
        "data": delete_account
    }

# DELETE verified school account
@router.delete("/school/verified/account/delete/user", status_code=status.HTTP_200_OK)
async def delete_school_account(user_id: str):
    account_to_delete = admin_services.delete_school_account(user_id)
    
    if not account_to_delete:
        raise exc.get("AccountNotFound")
    
    delete_account = admin_repositories.delete_verified_school_account(account_to_delete)

    if not delete_account:
        raise ExceptionRaised()
    
    return {
        "message": "Account Deleted Successfully",
        "data": delete_account
    }

# DELETE verified focal account
@router.delete("verified/focal-account/delete/user", status_code=status.HTTP_200_OK)
async def delete_specific_focal_account(user_id: str):
    account_to_delete = admin_services.delete_focal_account(user_id)
    
    if not account_to_delete:
        raise exc.get("AccountNotFound")
    
    delete_account = admin_repositories.delete_verified_focal_account(account_to_delete)
    
    if not delete_account:
        raise ExceptionRaised()
    
    return {
        "message": "Account Deleted Successfully",
        "data": delete_account
    }





