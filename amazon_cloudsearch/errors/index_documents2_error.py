from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IndexDocuments2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IndexDocuments2Error:
    def map(self, status_code: int, content: bytes) -> IndexDocuments2ErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


index_documents2_error_mapper: Final[ErrorMapper[IndexDocuments2ErrorBody]] = _IndexDocuments2Error()
