# Configuration placeholder
# In a real project, you might load settings from environment variables or a .env file
class Settings:
    DATABASE_URL: str = "sqlite:///./test.db"
    DEBUG: bool = True

settings = Settings()
