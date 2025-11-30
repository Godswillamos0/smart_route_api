import os
from dotenv import load_dotenv

load_dotenv()

SQL_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")
SECRET_KEY = os.getenv("SECRET_KEY")