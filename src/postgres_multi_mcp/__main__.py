import asyncio
from .server import create_server, _startup, _shutdown


def main() -> None:
    server = create_server()
    asyncio.run(_startup())
    try:
        server.run()
    finally:
        asyncio.run(_shutdown())


if __name__ == "__main__":
    main()
