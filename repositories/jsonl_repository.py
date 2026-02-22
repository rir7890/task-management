from repositories.protocols import FileRepository
from models.Task import Task
from managers.file_manager import file_operation
from pathlib import Path
from dataclasses import dataclass, field
from enum import Enum
import json
from audits.logger import logger
from typing import List, Dict, Optional


class FileMode(Enum):
    READ = 'r'
    WRITE = 'w'
    APPEND = 'a'


@dataclass
class JsonlRepository(FileRepository):
    file_path: Path = field(
        default=Path('data/data_file.jsonl'),
        init=False,
        repr=False
    )

    def __post_init__(self):
        if not self.file_path.exists():
            logger.error(f"File not found: {self.file_path}")
            raise FileNotFoundError(
                f"'{self.file_path}' does not exist in data directory."
            )
        logger.info(f"Using data file: {self.file_path}")

    def add_task(self, task: Task) -> Optional[Task]:
        try:
            with file_operation(self.file_path, FileMode.APPEND.value) as file:
                json.dump(task.to_dict(), file)
                file.write('\n')
            logger.info(f"Task Added Successfully. Task ID({task.id})")
            return task
        except Exception as e:
            logger.error(
                f"In '{self.add_task.__name__}' method, An Error occurred: {e} "
            )
            return False

    def get_all_task(self) -> List[Task]:
        tasks = []
        try:
            with file_operation(self.file_path, FileMode.READ.value) as file:
                for line in file:
                    if not line.strip():
                        continue

                    try:
                        task_data = json.loads(line)
                        task = Task.from_dict(task_data)
                        tasks.append(task)
                    except json.JSONDecodeError as e:
                        logger.warning(
                            f"Skipping invalid JSON line: {line.strip()}. Error: {e}"
                        )
            logger.info(
                f"All task data successfully fetched."
            )
            return tasks
        except Exception as e:
            logger.error(
                f"In '{self.get_all_task.__name__}' method, An Error occurred: {e} "
            )
            return tasks

    def delete_task(self, task_id: str) -> bool:
        tasks_to_keep = []
        task_found = False
        try:
            # Step 1: Read all tasks and filter
            with file_operation(self.file_path, FileMode.READ.value) as file:
                for line in file:
                    if not line.strip():
                        continue
                    try:
                        task = json.loads(line)
                        if task_id != task.get("id"):
                            tasks_to_keep.append(task)
                        else:
                            task_found = True
                    except json.JSONDecodeError as e:
                        logger.error(
                            f"In {self.delete_task.__name__} method, JSON error: {e}"
                        )
                        return False

            if not task_found:
                logger.warning(f"Task with id {task_id} not found.")
                return False

            # Step 2: Write remaining tasks back
            with file_operation(self.file_path, FileMode.WRITE.value) as file:
                for t in tasks_to_keep:
                    # json.dump(t, file)
                    # file.write("\n")
                    file.write(json.dumps(t) + "\n")

            logger.info(f"Task with id {task_id} deleted successfully.")
            return task_found
        except Exception as e:
            logger.error(
                f"In {self.delete_task.__name__} method, an error occurred: {e}"
            )
            return False

    def delete_all_tasks(self) -> bool:
        try:
            with file_operation(self.file_path, FileMode.WRITE.value) as f:
                pass  # Opening in write mode clears the file
            logger.info("All data deleted successfully.")
            return True
        except Exception as e:
            logger.error(
                f"In {self.delete_all_tasks.__name__} method, an error occurred: {e}"
            )
            return False

    def update_task(self, task_id: str, updated_data: Dict) -> Optional[Task]:
        try:
            records = []
            found_record = None

            # Read existing records
            with file_operation(self.file_path, FileMode.READ.value) as file:
                for line in file:
                    record = json.loads(line)
                    if record["id"] == task_id:
                        record.update(updated_data)
                        found_record = record
                    records.append(record)

            # If task not found
            if not found_record:
                logger.warning(
                    f"In {self.update_task.__name__} method, Task not found."
                )
                return False

            # Rewrite file
            with file_operation(self.file_path, FileMode.WRITE.value) as file:
                for record in records:
                    file.write(json.dumps(record) + "\n")

            logger.info("Data Updated Successfully.")
            return Task.from_dict(found_record)
        except Exception as e:
            logger.error(
                f"In {self.update_task.__name__} method, an error occurred: {e}"
            )
            return False

    def find_by_id(self, task_id: str) -> Optional[Task]:
        try:
            # Step 1: Read all tasks and filter
            with file_operation(self.file_path, FileMode.READ.value) as file:
                for line in file:
                    if not line.strip():
                        continue
                    try:
                        task = json.loads(line)
                        if task_id == task.get("id"):
                            return Task.from_dict(task)
                    except json.JSONDecodeError as e:
                        logger.error(
                            f"In {self.find_by_id.__name__} method, JSON error: {e}"
                        )

            logger.info("Task Not Found, Retry Using Another Task Id.")
            return False
        except Exception as e:
            logger.error(
                f"In {self.find_by_id.__name__} method, an error occurred: {e}"
            )
            return False
