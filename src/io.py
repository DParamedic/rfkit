from typing import TextIO, Any
import re
from pathlib import Path
from io import StringIO, TextIOBase

from.result import Result
from .network import Network
from .touchstone import parse_touchstone

def valid_path(path: str | Path) -> Result[Path | None]:
    if isinstance(path, str):
        path = Path(path)
    if re.fullmatch(r"\.[ghsyz]\d+?p", path.suffix):
        return Result(path)
    message = f"Файл не имеет правильного разрешения: ожидается '.snp', получено '{path.suffix}'."
    return Result(None, ValueError(message))

def read(file: TextIO, encoding: str | None = None) -> Result[Network | None]:
    if not file.name:
        message = "StringIO объект не имеет аттрибута name."
        return Result(None, ValueError(message))
    return Result(Network.from_dict(parse_touchstone(file, encoding)))
