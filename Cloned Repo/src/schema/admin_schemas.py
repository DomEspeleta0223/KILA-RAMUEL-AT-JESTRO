from pydantic import BaseModel, EmailStr
from util import SectionEnum

class AdminBaseSchema(BaseModel):
    class Config: 
        from_attributes = True

class AdminLoginSchema(AdminBaseSchema):
    email: EmailStr
    password: str

class GetAccountBySectionSchema(AdminBaseSchema):
    section: str