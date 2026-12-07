from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.search_exception import SearchException

SuggestErrorBody: TypeAlias = SearchException | RawError


@dataclass(frozen=True, slots=True)
class _SuggestError:
    def map(self, status_code: int, content: bytes) -> SuggestErrorBody:
        match status_code:
            case 400:
                return decode_json[SearchException](content)
            case _:
                return RawError(status_code, content)


suggest_error_mapper: Final[ErrorMapper[SuggestErrorBody]] = _SuggestError()
