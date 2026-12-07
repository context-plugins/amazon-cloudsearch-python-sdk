from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """A description of the error returned by the search service."""


class SearchExceptionErrorDict(TypedDict):
    message: NotRequired[str]
