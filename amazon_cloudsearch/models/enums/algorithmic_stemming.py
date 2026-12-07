from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AlgorithmicStemming(str, Enum):
    """The level of algorithmic stemming to perform: none, minimal, light, or full. The available levels vary depending
    on the language. For more information, see Language Specific Text Processing Settings in the Amazon CloudSearch
    Developer Guide"""

    NONE = "none"
    MINIMAL = "minimal"
    LIGHT = "light"
    FULL = "full"

    __str__ = str.__str__


AlgorithmicStemmingOrStr: TypeAlias = Annotated[AlgorithmicStemming | str, open_enum_validator(AlgorithmicStemming)]
