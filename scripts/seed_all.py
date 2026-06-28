#!/usr/bin/env python3
"""Reset and seed all demo data. Run from project root."""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.db.session import SessionLocal, reset_db, engine
from backend.platform.adapter import reload_adapters
from backend.platform import tool_impl  # noqa: F401
from backend.graph.neo4j_client import graph_client
from backend.services.seed_service import export_seed_json, seed_database


async def main() -> None:
    reload_adapters()
    db_file = "./praxis.db"
    if "sqlite" in str(engine.url) and os.path.exists(db_file):
        try:
            os.remove(db_file)
            print(f"Removed {db_file}")
        except PermissionError:
            print(f"{db_file} in use — resetting schema in place")

    await reset_db()
    async with SessionLocal() as session:
        result = await seed_database(session, force=True)
    print("Database seeded:")
    for domain, stats in result.items():
        if domain != "skipped" and isinstance(stats, dict):
            print(f"  {domain}:")
            for k, v in stats.items():
                print(f"    {k}: {v}")

    json_path = export_seed_json()
    print(f"Exported seed reference: {json_path}")

    await graph_client.connect()
    await graph_client.seed()
    print("Graph layer ready")
    await graph_client.close()
    print("Done. Start backend: uvicorn backend.main:app --reload --port 8000")


if __name__ == "__main__":
    asyncio.run(main())
