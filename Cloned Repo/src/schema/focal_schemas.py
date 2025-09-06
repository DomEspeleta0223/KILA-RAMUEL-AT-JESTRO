from util import OfficeEnum, SectionEnum
from datetime import datetime
from typing import Optional, List, Union
from pydantic import BaseModel, model_validator, EmailStr, Field

class FocalBaseSchema(BaseModel):
    class Config: 
        from_attributes = True

# *Account Schemas
class FocalAccountRegistrationSchema(FocalBaseSchema):
    user_id: str = Field(default="PENDING", exclude=True)
    first_name: str
    last_name: str
    middle_name: str
    office: OfficeEnum
    section_designation: str = Field(default="NULL", exclude=True)
    email: EmailStr
    contact_number: str
    password: str
    confirm_password: str    
    registration_date: str = Field(default="PENDING", exclude=True)
    avatar: str = Field(default="NULL", exclude=True)


    @model_validator(mode="after")
    def check_passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self

    @property
    def full_name(self) -> str:
        return f"{self.last_name}, {self.first_name} {self.middle_name}".strip()

class FocalAccountLoginSchema(FocalBaseSchema):
    email: str
    password: str 

class FocalAccountUpdateSchema(FocalBaseSchema):
    first_name: str 
    last_name: str
    middle_name: Optional[str]
    email: EmailStr = None # Not OPTIONAL
    contact_number: Optional[str] = None

    @property
    def full_name(self) -> str:
        middle_name = f"{self.middle_name}" if self.middle_name else ""
        return f"{self.last_name}, {self.first_name} {middle_name}".strip()

class FocalDesignationUpdateSchema(FocalBaseSchema):
    user_id: str
    designation: SectionEnum

class FocalForgetPasswordSchema(FocalBaseSchema):
    email: str

class FocalSetNewPasswordSchema(FocalBaseSchema):
    password: str

class AvatarUpdateSchema(FocalBaseSchema):
    avatar: str

# *Task Schemas
# add features to count the assigned, submitted, not yet submitted, missing
class CreateTask(FocalBaseSchema):
    creator_id: str
    title: str
    description: Optional[str] = None
    deadline: Union[str, datetime] = "2025-08-30 11:59"
    schools_required: Optional[List]
    accounts_required: Optional[List]
    link: Optional[List] = None
    task_status: str = "ONGOING"
    task_status_message: str = None
    
    @property
    def deadline_obj(self) -> datetime:
        if isinstance (self.deadline, str):
            added_milisec = f"{self.deadline}:59"
            duedate = datetime.strptime(added_milisec, "%Y-%m-%d %H:%M:%S")
            return duedate
        else: 
            return self.deadline
        
class UpdateTask(FocalBaseSchema):
    title: Optional[str]
    description: Optional[str] = None
    deadline: Optional[str] = "2025-08-30 11:59"
    schools_required: Optional[List]
    accounts_required: Optional[List]
    link: Optional[List] = None
    
    @property
    def deadline_obj(self) -> datetime:
        added_milisec = f"{self.deadline}:59"
        duedate = datetime.strptime(added_milisec, "%Y-%m-%d %H:%M:%S")
        return duedate

# *Comment Schema
class CreateComment(FocalBaseSchema):
    message: str
    task_id: str
    focal_id: str