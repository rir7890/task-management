from repositories.jsonl_repository import JsonlRepository
from models.Task import Task
from typing import Dict, Union, Optional
from audits.logger import logger


class FileServices:
    def __init__(self, repo: JsonlRepository):
        self.repo = repo

    def create_task(self, data: Dict) -> Optional[Task]:
        task = Task(
            title=data.get("title"),
            priority=data.get("priority"),
            description=data.get("description"),
            status=data.get("status"),
        )
        return self.repo.add_task(task)

    def delete_task(self, task_id: str) -> bool:
        if not task_id:
            logger.warning(
                f"In {self.delete_task.__name__} method, Task Id is empty."
            )
            return False
        return self.repo.delete_task(task_id)

    def update_task(self, task_id: str, data: Dict) -> Union[Task, Dict]:
        if not task_id:
            logger.warning(
                f"In {self.update_task.__name__} method, Task Id is empty."
            )
            return False

        # Prevent updating ID
        if data and any(k.lower() == "id" for k in data):
            logger.warning(
                f"In {self.update_task.__name__} method, Id cannot be updated."
            )
            return False
        return self.repo.update_task(task_id, data)

    def find_task(self, task_id: str) -> Union[Task, bool]:
        if not task_id:
            logger.warning(
                f"In {self.find_task.__name__} method, Task Id is empty."
            )
            return False
        return self.repo.find_by_id(task_id)
