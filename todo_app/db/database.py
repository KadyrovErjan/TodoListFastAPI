from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from .models import Users, Tasks

async def init_db():
    client = AsyncIOMotorClient(
        'mongodb+srv://admin:admin@cluster0.wnjv3ux.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0'
    )
    database = client['python3']
    await init_beanie(database=database, document_models=[Users, Tasks])


