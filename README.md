# postgres-multi-mcp

An MCP server that exposes multiple named PostgreSQL databases simultaneously as tools.

## Features

- Connect to multiple PostgreSQL databases, each identified by a logical name
- Expose per-database query, schema inspection, and write tools via MCP
- Configuration via environment variables or a config file

## Setup

```bash
uv sync
```

## Configuration

Databases are declared as a JSON mapping of logical name → connection DSN:

```bash
export POSTGRES_DATABASES='{"main": "postgresql://user:pass@localhost/mydb", "analytics": "postgresql://user:pass@localhost/analyticsdb"}'
```

## Running

```bash
uv run postgres-multi-mcp
```

## Development

```bash
uv run pytest
```
