from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from mcp.server.fastmcp import FastMCP
from .config import settings
from .pool import open_pools, close_pools


@asynccontextmanager
async def lifespan(server: FastMCP) -> AsyncIterator[None]:
    if not settings.databases:
        raise RuntimeError(
            "No databases configured. Set POSTGRES_DATABASES env var."
        )
    await open_pools(settings.databases)
    try:
        yield
    finally:
        await close_pools()


mcp = FastMCP("postgres-multi-mcp", lifespan=lifespan)