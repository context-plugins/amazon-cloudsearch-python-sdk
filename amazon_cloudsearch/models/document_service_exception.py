from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentServiceException(SdkBaseModel):
    status: Optional[str] = UNSET
    """The return status of a document upload request, error or success."""

    message: Optional[str] = UNSET
    """The description of the errors returned by the document service."""


class DocumentServiceExceptionDict(TypedDict):
    status: NotRequired[str]
    message: NotRequired[str]
