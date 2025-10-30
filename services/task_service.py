from typing import List, Optional

from entites.task import Task
from repositories.task_repository import TaskRepository


class TaskService:
    """Business logic around tasks."""

    def __init__(self, repo: TaskRepository):
        self._repo = repo

    async def create_task(self, title: str) -> Task:
        # Basic validation/business rules can be added here
        if not title or not title.strip():
            raise ValueError("title must not be empty")
        task = Task(id=None, title=title.strip())
        return await self._repo.add_task(task)

    async def get_tasks(self) -> List[Task]:
        return await self._repo.get_tasks()

    async def get_task(self, task_id: int) -> Optional[Task]:
        return await self._repo.get_task_by_id(task_id)

    async def update_task(self, task_id: int, title: str | None = None, done: bool | None = None) -> Optional[Task]:
        existing = await self._repo.get_task_by_id(task_id)
        if existing is None:
            return None
        if title is not None:
            existing.title = title.strip()
        if done is not None:
            existing.done = bool(done)
        return await self._repo.update(existing)

    async def delete_task(self, task_id: int) -> bool:
        return await self._repo.delete(task_id)