from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteIndexFieldErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteIndexFieldError:
    def map(self, status_code: int, content: bytes) -> DeleteIndexFieldErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_index_field_error_mapper: Final[ErrorMapper[DeleteIndexFieldErrorBody]] = _DeleteIndexFieldError()
