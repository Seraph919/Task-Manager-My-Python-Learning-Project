from pydantic_settings import BaseSettings

class Settings(BaseSettings):
  model_config = {"env_file": ".env",
                  "extra": "ignore"}
  database_url: str
  api_port: int
  api_key: str

settings = Settings()
print(settings.dict)
# print(settings.database_url)