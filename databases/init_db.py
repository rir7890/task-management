
from databases.sqlite_db import engine
from models.sqlite_task import Task
from databases.sqlite_db import Base

Base.metadata.create_all(bind=engine)
