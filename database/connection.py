import asyncpg
from database.config import DB_CONFIG


class Database:
    """
    Manages an asyncpg pool and provides lifecycle helpers.
    The pool is created in app startup and closed on cleanup.
    """

    def __init__(self, dsn_config: dict = DB_CONFIG):
        self._config = dsn_config
        self.pool: asyncpg.pool.Pool | None = None

    async def create_pool(self) -> None:
        self.pool = await asyncpg.create_pool(**self._config)

    async def close_pool(self) -> None:
        if self.pool:
            await self.pool.close()

    async def acquire(self) -> asyncpg.connection.Connection:
        if not self.pool:
            raise RuntimeError("Pool not initialized")
        return await self.pool.acquire()

    async def release(self, conn: asyncpg.connection.Connection) -> None:
        if not self.pool:
            raise RuntimeError("Pool not initialized")
        await self.pool.release(conn)
