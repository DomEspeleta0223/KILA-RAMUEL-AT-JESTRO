from .school_schemas import (
    SchoolBaseSchema,
    SchoolAccountRegistrationSchema,
    SchoolAccountLoginSchema,
    SchoolAccountUpdateSchema,
    SchoolForgetPasswordSchema,
    SchoolSetNewPasswordSchema,
    UpdateRemarks
)

from .focal_schemas import (
    FocalBaseSchema,
    FocalAccountRegistrationSchema,
    FocalAccountLoginSchema,
    FocalAccountUpdateSchema,
    FocalForgetPasswordSchema,
    FocalSetNewPasswordSchema,
    CreateTask,
    UpdateTask
)

from .admin_schemas import (
    AdminBaseSchema,
    AdminLoginSchema
)


__all__ = {
    #school
    "SchoolBaseSchema",
    "School_Account_Registration_Schema",
    "School_Account_Login_Schema",
    "School_Account_Update_Schema",
    "School_Forget_Password_Schema",
    "School_Set_New_Password_Schema",
    "UpdateRemarks",

    #focal
    "FocalBaseSchema",
    "FocalAccountRegistrationSchema",
    "FocalAccountLoginSchema"
    "FocalAccountUpdateSchema",
    "FocalForgetPasswordSchema",
    "FocalSetNewPasswordSchema",
    "CreateTask",
    "UpdateTask",

    #admin
    "AdminBaseSchema",
    "AdminLoginSchema",
}