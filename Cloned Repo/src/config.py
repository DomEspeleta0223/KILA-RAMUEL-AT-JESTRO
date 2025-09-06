# #DB-BACKEND CONNECTION CONFIGS
# from pydantic_settings import BaseSettings
# from pydantic import field_validator

# class Settings(BaseSettings):
#     MYSQL_HOST: str
#     MYSQL_PORT: str
#     MYSQL_USER: str
#     MYSQL_PASSWORD: str
#     MYSQL_DB: str

#     @property
#     def DATABASE_URL(self) -> str:
#         return f"mysql+aiomysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DB}"

#     """
#     for frontend connection
#     """
#     # FRONTEND CONNECTION - Uncomment these lines for frontend configuration
#     # ALLOWED_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000"
#     # ALLOWED_METHODS: str = "GET,POST,PUT,DELETE,OPTIONS"
#     # ALLOWED_HEADERS: str = "Content-Type,Authorization"
    
#     # @field_validator("ALLOWED_ORIGINS")
#     # def parse_allowed_origins(cls, v: str) -> list[str]:
#     #     return [origin.strip() for origin in v.split(",")] if v else []


#     class Config: 
#         env_file = ".env"
#         env_file_encoding = "utf-8"
#         case_sensitive = True
#         extra = "allow"

# settings = Settings()
