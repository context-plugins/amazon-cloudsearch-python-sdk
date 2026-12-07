from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexFieldType(str, Enum):
    INT = "int"
    DOUBLE = "double"
    LITERAL = "literal"
    TEXT = "text"
    DATE = "date"
    LATLON = "latlon"
    INT_ARRAY = "int-array"
    DOUBLE_ARRAY = "double-array"
    LITERAL_ARRAY = "literal-array"
    TEXT_ARRAY = "text-array"
    DATE_ARRAY = "date-array"

    __str__ = str.__str__


IndexFieldTypeOrStr: TypeAlias = Annotated[IndexFieldType | str, open_enum_validator(IndexFieldType)]
