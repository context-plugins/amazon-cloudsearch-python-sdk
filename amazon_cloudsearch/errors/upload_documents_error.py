from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.document_service_exception import DocumentServiceException

UploadDocumentsErrorBody: TypeAlias = DocumentServiceException | RawError


@dataclass(frozen=True, slots=True)
class _UploadDocumentsError:
    def map(self, status_code: int, content: bytes) -> UploadDocumentsErrorBody:
        match status_code:
            case 400:
                return decode_json[DocumentServiceException](content)
            case _:
                return RawError(status_code, content)


upload_documents_error_mapper: Final[ErrorMapper[UploadDocumentsErrorBody]] = _UploadDocumentsError()
