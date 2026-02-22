from repositories.sqlite_repository import SqliteDBRepository
from models.sqlite_task import Task
from audits.logger import logger
from typing import Union, Dict


class SqliteServices:
    def __init__(self, repo: SqliteDBRepository):
        self.repo = repo

    def create_task(self, task: Dict) -> Union[bool, Task]:
        required_keys = {'title', 'description'}
        # Check if required keys exist
        if not required_keys.issubset(task.keys()):
            logger.warning(
                f"In {type(self).__name__}.{self.create_task.__name__}: "
                f"Missing required keys {required_keys - task.keys()}"
            )
            return False
        return self.repo.create_task(task)

    def delete_task(self, task_id: str) -> bool:
        if not task_id:
            logger.warning(
                f"In {self.delete_task.__name__} method, Task Id is empty."
            )
            return False
        return self.repo.delete_task(task_id)

    def find_task(self, task_id: str) -> Union[Task, bool]:
        if not task_id:
            logger.warning(
                f"In {self.find_task.__name__} method, Task Id is empty."
            )
            return False
        return self.repo.find_task(task_id)

    def validate_task(self, task_id: str) -> bool:
        if not task_id:
            logger.warning(
                f"In {self.validate_task.__name__} method, Task Id is empty."
            )
            return False
        return self.repo.validate_task(task_id)

    def modify_task(
        self,
        task_id: str,
        **updated_data
    ) -> Union[Task, bool]:
        if not task_id:
            logger.warning(
                f"In {self.validate_task.__name__} method, Task Id is empty."
            )
            return False
        return self.repo.modify_task(task_id=task_id, updated_data=updated_data)
