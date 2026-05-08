from mcp.server.fastmcp import FastMCP
from .config import settings
from .pool import open_pools, close_pools

mcp = FastMCP("postgres-multi-mcp")


async def _startup() -> None:
    """Validate config and open connection pools on server start."""
    if not settings.databases:
        raise RuntimeError(
            "No databases configured. Set POSTGRES_DATABASES env var."
        )
    
    await open_pools(settings.databases)    

async def _shutdown() -> None:
    """Close all connection pools on server stop."""
    await close_pools()

# ---------------------------------------------------------------------------
# Tools will be registered here, one set per named database.
# ---------------------------------------------------------------------------


def create_server() -> FastMCP:
    return mcp
