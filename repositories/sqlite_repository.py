from repositories.protocols import DataBaseRepository
from managers.sqlite_manager import sqlite_operation
from audits.logger import logger
from dataclasses import dataclass
from models.sqlite_task import Task
from typing import Union, Dict


@dataclass
class SqliteDBRepository(DataBaseRepository):
    """ Data Storing methods for sqlite database """

    def create_task(self, task: Dict) -> Union[bool, Dict]:
        try:
            with sqlite_operation() as db:
                new_task = Task(
                    title=task.get('title'),
                    description=task.get('description'),
                    priority=task.get('priority', 0),
                    status=task.get('status', False)
                )
                db.add(new_task)
                db.flush()
                db.refresh(new_task)
                logger.info(
                    f"Task Created Successfully."
                )
                return {
                    'id': new_task.id,
                    'title': new_task.title,
                    'description': new_task.description,
                    'status': new_task.status,
                    'priority': new_task.priority,
                }
        except Exception as e:
            logger.exception(
                f"In {type(self).__name__}.{self.create_task.__name__}: {e}"
            )
            return False

    def delete_task(self, task_id: str) -> bool:
        try:
            with sqlite_operation() as db:
                search_task = db.query(Task).filter(Task.id == task_id).first()
                if not search_task:
                    logger.warning(
                        f"Task Not Found."
                    )
                    return False
                db.delete(search_task)
                db.flush()
                logger.info(
                    f"Task Deleted Successfully."
                )
                return True
        except Exception as e:
            logger.exception(
                f"In {type(self).__name__}.{self.delete_task.__name__}: {e}"
            )
            return False

    def find_task(self, task_id: str) -> Union[Dict, bool]:
        try:
            with sqlite_operation() as db:
                search_task = db.query(Task).filter(Task.id == task_id).first()

                if not search_task:
                    logger.warning(
                        f"Task Not Found."
                    )
                    return False
                logger.info(
                    f"Task Found Successfully."
                )
                return {
                    'id': search_task.id,
                    'title': search_task.title,
                    'description': search_task.description,
                    'status': search_task.status,
                    'priority': search_task.priority,
                }
        except Exception as e:
            logger.exception(
                f"In {type(self).__name__}.{self.find_task.__name__}: {e}"
            )
            return False

    def validate_task(self, task_id: str) -> bool:
        try:
            with sqlite_operation() as db:
                return bool(db.query(Task).filter(Task.id == task_id).first())
        except Exception as e:
            logger.exception(
                f"In {type(self).__name__}.{self.validate_task.__name__}: {e}"
            )
            return False

    def modify_task(
        self,
        task_id: str,
        **updated_data
    ) -> Union[Dict, bool]:
        try:
            with sqlite_operation() as db:
                old_task = db.query(Task).filter(Task.id == task_id).first()

                if not old_task:
                    logger.warning(
                        f"Task Not Found."
                    )
                    return False
                for key, value in updated_data.items():
                    if hasattr(old_task, key):
                        setattr(old_task, key, value)
                db.flush()
                db.refresh(old_task)
                logger.info(
                    f"Task Updated Successfully."
                )
                return {
                    'id': old_task.id,
                    'title': old_task.title,
                    'description': old_task.description,
                    'status': old_task.status,
                    'priority': old_task.priority,
                }
        except Exception as e:
            logger.exception(
                f"In {type(self).__name__}.{self.validate_task.__name__}: {e}"
            )
            return False
