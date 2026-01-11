from todo_app.db.models import Users
from todo_app.db.schema import UserCreateSchema
from fastapi import APIRouter

user_router = APIRouter(prefix='/users', tags=['Users'])

@user_router.post('/', response_model=dict)
async def create_user(user: UserCreateSchema):
    db_user = Users(**user.model_dump())
    await db_user.insert()
    return {'message': 'Saved'}