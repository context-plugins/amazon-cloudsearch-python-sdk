from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IndexDocumentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IndexDocumentsError:
    def map(self, status_code: int, content: bytes) -> IndexDocumentsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


index_documents_error_mapper: Final[ErrorMapper[IndexDocumentsErrorBody]] = _IndexDocumentsError()
