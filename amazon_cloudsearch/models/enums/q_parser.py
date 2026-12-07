from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QParser(str, Enum):
    SIMPLE = "simple"
    STRUCTURED = "structured"
    LUCENE = "lucene"
    DISMAX = "dismax"

    __str__ = str.__str__


QParserOrStr: TypeAlias = Annotated[QParser | str, open_enum_validator(QParser)]
