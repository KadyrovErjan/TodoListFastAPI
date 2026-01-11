from beanie import Document, Link, Indexed
from enum import Enum
from datetime import datetime
from typing import Optional, List


class Status_Choices(str, Enum):
    to_do = 'to do'
    in_progress = 'in progress'
    done = 'done'
    expired = 'expired'

class Users(Document):
    email: str
    first_name: str
    username: str
    password: str
    created_at: datetime = datetime.utcnow()
    user_tasks: Optional[List[Link['Tasks']]] = None

    class Settings:
        name = 'users'

class Tasks(Document):
    user: Optional[Link[Users]] = None
    title: str
    description: str
    deadline: datetime
    status: Status_Choices = Status_Choices.to_do
    created_at: datetime = datetime.utcnow()

    class Settings:
        name = 'tasks'

