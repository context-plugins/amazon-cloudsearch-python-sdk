from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FuzzyMatching(str, Enum):
    """The level of fuzziness allowed when suggesting matches for a string: none, low, or high. With none, the specified
    string is treated as an exact prefix. With low, suggestions must differ from the specified string by no more than
    one character. With high, suggestions can differ by up to two characters. The default is none."""

    NONE = "none"
    LOW = "low"
    HIGH = "high"

    __str__ = str.__str__


FuzzyMatchingOrStr: TypeAlias = Annotated[FuzzyMatching | str, open_enum_validator(FuzzyMatching)]
