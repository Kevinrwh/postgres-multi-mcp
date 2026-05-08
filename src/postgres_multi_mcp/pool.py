import asyncpg

# Registry of named connection pools
_pools: dict[str, asyncpg.Pool] = {}

async def open_pools(databases: dict[str, str]) -> None:
    for name, dsn in databases.items():
        print(f"Opening pool for database: {name}")
        _pools[name] = await asyncpg.create_pool(dsn)

async def close_pools() -> None:
    for name, pool in _pools.items():
        print(f"Closing pool for database: {name}")
        await pool.close()
    _pools.clear()

def get_pool(name: str) -> asyncpg.Pool:
    pool = _pools.get(name)
    if pool is None:
        raise ValueError(f"No pool found for database: '{name}'")
    return pool