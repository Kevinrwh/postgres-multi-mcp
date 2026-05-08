import asyncio
from mcp.server.fastmcp import FastMCP
from .config import settings

mcp = FastMCP("postgres-multi-mcp")


async def _startup() -> None:
    """Validate config and open connection pools on server start."""
    if not settings.databases:
        raise RuntimeError(
            "No databases configured. Set POSTGRES_DATABASES env var."
        )
    # TODO: initialise asyncpg connection pools per named database


async def _shutdown() -> None:
    """Close all connection pools on server stop."""
    # TODO: close asyncpg connection pools


# ---------------------------------------------------------------------------
# Tools will be registered here, one set per named database.
# ---------------------------------------------------------------------------


def create_server() -> FastMCP:
    return mcp
