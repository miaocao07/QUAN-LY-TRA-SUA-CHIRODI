
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "chirodi-development-key")

    DB_SERVER = os.getenv("DB_SERVER", r".\SQLEXPRESS")
    DB_NAME = os.getenv("DB_NAME", "QUANLYTRASUA")
    DB_DRIVER = os.getenv(
        "DB_DRIVER",
        "ODBC Driver 18 for SQL Server"
    )
    DB_TRUSTED_CONNECTION = os.getenv(
        "DB_TRUSTED_CONNECTION",
        "yes"
    )
