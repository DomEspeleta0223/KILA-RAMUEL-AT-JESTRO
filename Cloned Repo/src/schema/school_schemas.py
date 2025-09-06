from datetime import datetime
from typing import Optional
from pydantic import BaseModel, model_validator, EmailStr

class SchoolBaseSchema(BaseModel):
    class Config: 
        from_attributes = True

# * Account Schemas
class SchoolAccountRegistrationSchema(SchoolBaseSchema):
    first_name: str 
    last_name: str
    middle_name: Optional[str]
    school_name: str
    school_address: str
    position: str  # either principal or focal
    email: EmailStr
    contact_number: str
    password: str
    confirm_password: str
    registration_date: datetime = datetime.now()
    active: bool
    avatar: str = None
    
    @model_validator(mode="after")
    def check_passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self

    @property
    def full_name(self) -> str:
        middle_name = f"{self.middle_name}" if self.middle_name else ""
        return f"{self.last_name}, {self.first_name} {middle_name}".strip()

class SchoolAccountLoginSchema(SchoolBaseSchema):
    email: EmailStr
    password: str 

class SchoolAccountUpdateSchema(SchoolBaseSchema):
    first_name: str 
    last_name: str
    middle_name: Optional[str]
    email: EmailStr = None #REMOVE OPTIONAL
    contact_number: Optional[str] = None

    @property
    def full_name(self) -> str:
        middle_name = f"{self.middle_name}" if self.middle_name else ""
        return f"{self.last_name}, {self.first_name} {middle_name}".strip()

class SchoolForgetPasswordSchema(SchoolBaseSchema):
    email: str

class SchoolSetNewPasswordSchema(SchoolBaseSchema):
    password: str

class DeleteAccount(SchoolBaseSchema):
    user_id: str

# *Task Schema
class UpdateRemarks(SchoolBaseSchema):
    task_id: str
    school_id: str

# *Comment Schema
class SchoolCreateComment(SchoolBaseSchema):
    message: str
    task_id: str
    school_id: str