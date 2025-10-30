from typing import Optional

import asyncpg

from entites.task import Task


class TaskRepository:
     def __init__(self, pool: asyncpg.Pool):
          self.pool = pool

     async def add_task(self, task: Task)-> Task:
          sql = "INSERT INTO tasks(title, done) VALUES ($1, $2) RETURNING id, created_at"
          async with self.pool.acquire() as connection:
               row = await connection.fetchrow(sql, task.title, task.done)
               task.id = row["id"]
               task.created_at = row["created_at"]
               return task

     async def get_tasks(self) -> list[Task]:
          sql = "SELECT * FROM tasks ORDER BY id;"
          async with self.pool.acquire() as connection:
               rows = await connection.fetch(sql)
               return [Task(r["id"], r["title"], r["done"], r["created_at"]) for r in rows]

     async def get_task_by_id(self, task_id: int) -> Optional[Task]:
          sql = "SELECT id, title, done, created_at FROM tasks WHERE id = $1;"
          async with self.pool.acquire() as conn:
               row = await conn.fetchrow(sql, task_id)
               if row is None:
                    return None
               return Task(row["id"], row["title"], row["done"], row["created_at"])

     async def update(self, task: Task) -> Optional[Task]:
          sql = "UPDATE tasks SET title = $1, done = $2 WHERE id = $3 RETURNING id, title, done, created_at;"
          async with self.pool.acquire() as conn:
               row = await conn.fetchrow(sql, task.title, task.done, task.id)
               if row is None:
                    return None
               return Task(row["id"], row["title"], row["done"], row["created_at"])

     async def delete(self, task_id: int) -> bool:
          sql = "DELETE FROM tasks WHERE id = $1;"
          async with self.pool.acquire() as conn:
               res = await conn.execute(sql, task_id)
               # asyncpg returns status like 'DELETE 1' or 'DELETE 0'
               return res.startswith("DELETE") and not res.endswith(" 0")
