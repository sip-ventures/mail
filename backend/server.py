import logging

from fastapi import APIRouter, FastAPI
from starlette.middleware.cors import CORSMiddleware

from brand.router import router as brand_router
from core.config import settings
from core.public_config import router as config_router
from core.supabase import close_client
from reports.router import router as reports_router
from templates.router import router as templates_router
from tracking.router import router as tracking_router
from workspace.router import router as workspace_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

app = FastAPI(title="Studio Mail API")

api_router = APIRouter(prefix="/api")


@api_router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


api_router.include_router(config_router)
api_router.include_router(workspace_router)
api_router.include_router(brand_router)
api_router.include_router(templates_router)
api_router.include_router(reports_router)
api_router.include_router(tracking_router)
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("shutdown")
async def shutdown() -> None:
    await close_client()
