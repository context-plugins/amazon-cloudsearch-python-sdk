from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_service_warning import DocumentServiceWarning, DocumentServiceWarningDict


class UploadDocumentsResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of an UploadDocumentsRequest."""

    adds: Optional[int] = UNSET
    """The number of documents that were added to the search domain."""

    deletes: Optional[int] = UNSET
    """The number of documents that were deleted from the search domain."""

    warnings: Optional[list[DocumentServiceWarning]] = UNSET
    """Any warnings returned by the document service about the documents being uploaded."""


class UploadDocumentsResponseDict(TypedDict):
    status: NotRequired[str]
    adds: NotRequired[int]
    deletes: NotRequired[int]
    warnings: NotRequired[list[DocumentServiceWarningDict]]
