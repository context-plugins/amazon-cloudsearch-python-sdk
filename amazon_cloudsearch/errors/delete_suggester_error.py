from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSuggesterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSuggesterError:
    def map(self, status_code: int, content: bytes) -> DeleteSuggesterErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_suggester_error_mapper: Final[ErrorMapper[DeleteSuggesterErrorBody]] = _DeleteSuggesterError()
