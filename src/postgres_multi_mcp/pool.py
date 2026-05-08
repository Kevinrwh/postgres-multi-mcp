import asyncpg
from typing import Optional

# Registry of named connection pools

_pools: dict[str, asyncpg.Pool] = {}

async def open_pools(databases: dict[str, str]) -> None:
    for name, dsn in databases.items():
        print(f"Opening pool for database: {name}")
        _pools[name] = await asyncpg.create_pool(dsn)