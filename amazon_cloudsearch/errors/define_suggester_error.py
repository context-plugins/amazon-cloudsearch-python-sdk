from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DefineSuggesterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DefineSuggesterError:
    def map(self, status_code: int, content: bytes) -> DefineSuggesterErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


define_suggester_error_mapper: Final[ErrorMapper[DefineSuggesterErrorBody]] = _DefineSuggesterError()
