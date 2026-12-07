from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DefineIndexFieldErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DefineIndexFieldError:
    def map(self, status_code: int, content: bytes) -> DefineIndexFieldErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


define_index_field_error_mapper: Final[ErrorMapper[DefineIndexFieldErrorBody]] = _DefineIndexFieldError()
