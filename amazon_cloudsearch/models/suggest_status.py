from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuggestStatus(SdkBaseModel):
    timems: Optional[int] = UNSET
    """How long it took to process the request, in milliseconds."""

    rid: Optional[str] = UNSET
    """The encrypted resource ID for the request."""


class SuggestStatusDict(TypedDict):
    timems: NotRequired[int]
    rid: NotRequired[str]
