class Config:
    DEBUG = True
    TESTING = False
    DATABASE_URI = 'sqlite:///app.db'
    SECRET_KEY = 'your_secret_key_here'
    # Add other configuration variables as needed

# You can also load environment variables from a .env file if needed
# from dotenv import load_dotenv
# import os
# load_dotenv()
# DATABASE_URI = os.getenv('DATABASE_URI', DATABASE_URI)
# SECRET_KEY = os.getenv('SECRET_KEY', SECRET_KEY)