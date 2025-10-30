from aiohttp import web
import asyncpg

from database.config import DB_CONFIG, SERVER_HOST, SERVER_PORT
from database.initializer import ensure_schema
from repositories.task_repository import TaskRepository
from services.task_service import TaskService
from api.routes import register_routes


async def on_startup(app: web.Application):
    # create pool and store it on the app
    app["db_pool"] = await asyncpg.create_pool(**DB_CONFIG)
    # ensure schema using the freshly created pool
    await ensure_schema(app["db_pool"])

    # instantiate repo/service and store on app (dependency injection)
    app["task_repo"] = TaskRepository(app["db_pool"])
    app["task_service"] = TaskService(app["task_repo"])


async def on_cleanup(app: web.Application):
    # close pool (if exists)
    pool = app.get("db_pool")
    if pool is not None:
        await pool.close()


def create_app() -> web.Application:
    app = web.Application()
    # register aiohttp lifecycle signals
    app.on_startup.append(on_startup)
    app.on_cleanup.append(on_cleanup)

    # register routes (they will use request.app["task_service"])
    register_routes(app, None)  # routes will read service from app at request time

    return app


if __name__ == "__main__":
    app = create_app()
    web.run_app(app, host=SERVER_HOST, port=SERVER_PORT)
