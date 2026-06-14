from fastapi import FastAPI

from app.api.testcase_routes import router as testcase_router
from app.config.settings import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
)

app.include_router(testcase_router)
