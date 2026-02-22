# ======== file based testing ========#

# from services.file_service import FileServices
# from repositories.jsonl_repository import JsonlRepository

# repo = JsonlRepository()
# task_service = FileServices(repo)

# data = {
#     'title': 'Task1',
#     'description': 'This is the first task',
#     'priority': 3,
#     'status': False,
# }

# task = task_service.create_task(data)

# if not isinstance(task, bool):
#     print(task.to_dict())
# result = task_service.find_task(
#     task_id="fed9d6fc-e722-4676-8cd1-d0a1c0c31113")
# print(result)

# result = task_service.find_task(
#     task_id="d9eabd04-80b7-44e1-8a0e-88862aae632e")
# print(result)


### =========== sqlite database testing =====###

# import pdb
# from services.sqlite_service import SqliteServices
# from repositories.sqlite_repository import SqliteDBRepository

# repo = SqliteDBRepository()
# task_service = SqliteServices(repo)

# data = {
#     'title': 'Task1',
#     'description': 'This is the first task',
#     'priority': 3,
#     'status': False,
# }

# new_task = task_service.create_task(data)

# if new_task:
#     print(new_task)

# found_task = task_service.find_task("6c5210a8-3ff1-4eee-8a97-a80d5c234b93")

# if found_task:
#     print(found_task)

# pdb.set_trace()

# task_find = task_service.validate_task("6c5210a8-3ff1-4eee-8a97-a80d5c234b93")
# locals()
# breakpoint()
# print(task_find)
