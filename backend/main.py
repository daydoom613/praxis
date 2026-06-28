import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings
from backend.db.session import SessionLocal, init_db
from backend.graph.neo4j_client import graph_client
from backend.platform.adapter import reload_adapters
from backend.platform import tool_impl  # noqa: F401 — register tools
from backend.routes.api import router
from backend.services.nba_service import seed_database

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    reload_adapters()
    await init_db()
    async with SessionLocal() as session:
        await seed_database(session)
    await graph_client.connect()
    await graph_client.seed(settings.praxis_domain)
    logger.info("Praxis AI backend ready — domains: vfx, saas_sales")
    yield
    await graph_client.close()


app = FastAPI(
    title="Praxis AI",
    description="Intelligent Next Best Action Platform",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
