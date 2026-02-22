from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, TextIO


@contextmanager
def file_operation(file_path: Path | str, mode: str) -> Iterator[TextIO]:
    file = open(file_path, mode, encoding="utf-8")
    try:
        yield file
    finally:
        file.close()
