import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY = os.getenv("SECRET_KEY")

    # It retrieve the database URL from my .env environment configuration 
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL") 

    SQLALCHEMY_TRACK_MODIFICATIONS = False