from typing import Protocol, List, Optional, Dict, Union
from models.Task import Task
from models.sqlite_task import Task as T
from abc import ABC, abstractmethod


class FileRepository(Protocol):
    """Data storing methods for file"""

    def add_task(
        self, task: Task
    ) -> bool: ...

    def get_all_task(self) -> List[Task]: ...

    def delete_task(self, task_id: str) -> bool: ...

    def find_by_id(self, task_id: str) -> Optional[Task]: ...

    def check_task(self, task_id: str) -> bool: ...

    def delete_all_tasks(self) -> bool: ...

    def update_task(
        self,
        task_id: str,
        updated_data: Dict
    ) -> Optional[Task]: ...


class DataBaseRepository(ABC):
    """ Data storing methods for Databases"""

    @abstractmethod
    def create_task(self, task: T) -> Union[bool, Dict]: ...

    def all_task(self) -> List[Dict]:
        raise NotImplementedError(
            f"{self.all_task.__name__} method is not implemented."
        )

    @abstractmethod
    def delete_task(self, task_id: str) -> bool: ...

    @abstractmethod
    def find_task(self, task_id: str) -> Union[Dict, bool]: ...

    @abstractmethod
    def validate_task(self, task_id: str) -> bool: ...

    def delete_all_tasks(self) -> bool:
        raise NotImplementedError(
            f"{self.delete_all_tasks.__name__} method is not implemented."
        )

    @abstractmethod
    def modify_task(self, task_id: str,
                    **updated_data) -> Union[Dict, bool]: ...
