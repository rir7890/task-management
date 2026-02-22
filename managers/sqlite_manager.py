from contextlib import contextmanager
from databases.sqlite_db import SessionLocal


@contextmanager
def sqlite_operation():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()
