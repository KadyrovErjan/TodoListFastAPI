from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List
from .models import Status_Choices

class UserCreateSchema(BaseModel):
    email: EmailStr
    first_name: str
    username: str
    password: str

class UserUpdateSchema(BaseModel):
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    username: Optional[str] = None
    password: str

class UserOutSchema(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    username: str
    password: str
    created_at: datetime

class TaskCreateSchema(BaseModel):
    title: str
    description: str
    deadline: datetime

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    status: Optional[Status_Choices] = None


class TaskOutSchema(BaseModel):
    id: int
    title: str
    description: str
    deadline: datetime
    status: Status_Choices
    created_at: datetime
    user: Optional[int] = None




