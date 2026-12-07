from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BuildSuggestersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BuildSuggestersError:
    def map(self, status_code: int, content: bytes) -> BuildSuggestersErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


build_suggesters_error_mapper: Final[ErrorMapper[BuildSuggestersErrorBody]] = _BuildSuggestersError()
