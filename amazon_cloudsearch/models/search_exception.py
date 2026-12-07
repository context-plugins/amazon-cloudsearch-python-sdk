from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchException(SdkBaseModel):
    message: Optional[str] = UNSET
    """A description of the error returned by the search service."""


class SearchExceptionDict(TypedDict):
    message: NotRequired[str]
