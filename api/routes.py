import json
from datetime import datetime

from services.task_service import TaskService
from aiohttp import web

def register_routes(app:web.Application, task_service:TaskService) -> None:
    app["task_service"] = task_service
    app.router.add_get("/tasks", get_tasks)
    app.router.add_post("/tasks", create_task)
    app.router.add_get("/tasks/{id:\d+}", get_task_by_id)
    app.router.add_put("/tasks/{id:\d+}", update_task)
    app.router.add_delete("/tasks/{id:\d+}", delete_task)
    
def _task_service(request: web.Request) -> TaskService:
    return request.app["task_service"]

async def get_tasks(request: web.Request) -> web.Response:
    task_service = _task_service(request)
    tasks = await task_service.get_tasks()
    return web.json_response([t.to_dict() for t in tasks], dumps=lambda d: json.dumps(d, default=json_serializer))


async def create_task(request: web.Request) -> web.Response:
    task_service = _task_service(request)
    try:
        payload = await request.json()
    except Exception:
        return web.json_response({"error": "Invalid JSON"}, status=400)

    title = payload.get("title")
    if not title:
        return web.json_response({"error": "Missing field: title"}, status=400)

    try:
        task = await task_service.create_task(title)
    except ValueError as e:
        return web.json_response({"error": str(e)}, status=400)

    return web.json_response(task.to_dict(), status=201)


async def get_task_by_id(request: web.Request) -> web.Response:
    task_service = _task_service(request)
    task_id = int(request.match_info["id"])
    task = await task_service.get_task(task_id)
    if task is None:
        return web.json_response({"error": "Not found"}, status=404)
    return web.json_response(task.to_dict(), dumps=lambda d: json.dumps(d, default=json_serializer))


async def update_task(request: web.Request) -> web.Response:
    task_service = _task_service(request)
    task_id = int(request.match_info["id"])
    try:
        payload = await request.json()
    except Exception:
        return web.json_response({"error": "Invalid JSON"}, status=400)

    title = payload.get("title")
    done = payload.get("done")  # could be True/False or omitted
    updated = await task_service.update_task(task_id, title=title, done=done)
    if updated is None:
        return web.json_response({"error": "Not found"}, status=404)
    return web.json_response(updated.to_dict(), dumps=lambda d: json.dumps(d, default=json_serializer))


async def delete_task(request: web.Request) -> web.Response:
    task_service = _task_service(request)
    task_id = int(request.match_info["id"])
    ok = await task_service.delete_task(task_id)
    if not ok:
        return web.json_response({"error": "Not found"}, status=404)
    return web.json_response({"status": "deleted"})

def json_serializer(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f'Type {type(obj)} not serializable')