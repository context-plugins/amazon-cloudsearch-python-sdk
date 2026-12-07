from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentServiceWarning(SdkBaseModel):
    message: Optional[str] = UNSET
    """The description for a warning returned by the document service."""


class DocumentServiceWarningDict(TypedDict):
    message: NotRequired[str]
