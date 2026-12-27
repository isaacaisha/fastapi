from pydantic import ConfigDict
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

# Define the Settings class
class Settings(BaseSettings):
    model_config = ConfigDict( env_file=".env", extra="ignore")

    admin_host: str
    admin_port: int
    admin_password: str 
    admin_database: str
    admin_user: str 
    admin_algorithm: str 
    admin_access_token_expire_minutes: int 
    admin_database_url: str
    admin_oauth2_secret_key: str
    anthropic_api_key: str = ""
    anthropic_model: str = "claude-haiku-5-5"
    # Limits of the public demo, to keep the bill small
    daily_messages_per_user: int = 20
    daily_messages_total: int = 100


# Create an instance of the Settings class
settings = Settings()
