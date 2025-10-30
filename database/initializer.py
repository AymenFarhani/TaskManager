import asyncpg


CREATE_TASKS_SQL = """
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    done BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);
"""


async def ensure_schema(pool: asyncpg.pool.Pool) -> None:
    """
    Run schema creation SQL using a pooled connection.
    This is idempotent thanks to CREATE TABLE IF NOT EXISTS.
    """
    async with pool.acquire() as conn:
        await conn.execute(CREATE_TASKS_SQL)
