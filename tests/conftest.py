import os

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///./test_praxis.db"

import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from backend.main import app
from backend.db.session import reset_db, SessionLocal
from backend.platform.adapter import reload_adapters
from backend.platform import tool_impl  # noqa: F401
from backend.services.nba_service import seed_database


@pytest_asyncio.fixture
async def client():
    reload_adapters()
    await reset_db()
    async with SessionLocal() as session:
        await seed_database(session, force=True)
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
