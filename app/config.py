import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    MONGO_URI = os.getenv(
        "MONGO_URI",
        "mongodb://localhost:27017/"
    )

    DATABASE_NAME = os.getenv(
        "DATABASE_NAME",
        "tasknexus"
    )

    if not SECRET_KEY:
        raise ValueError("SECRET_KEY is missing from environment")