class Settings:
    secret_key: str = "supersecretchangeinprod"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24
    database_url: str = "sqlite+aiosqlite:///./TaskManager.db"


settings = Settings()
