from pymongo import MongoClient 
from app.config import Config 

client = MongoClient(
    Config.MONGO_URI,
    ServerSelectionTimeoutMS=5000
)

db = client[Config.DATABASE_NAME]

tasks_collection = db["tasks"]


def check_database():
    try:
        client.admin.command("ping")
        return True 
    except Exception:
        return False 
    