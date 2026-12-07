from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hit import Hit, HitDict


class Hits(SdkBaseModel):
    found: Optional[int] = UNSET
    """The total number of documents that match the search request."""

    start: Optional[int] = UNSET
    """The index of the first matching document."""

    cursor: Optional[str] = UNSET
    """A cursor that can be used to retrieve the next set of matching documents when you want to page through a large
    result set."""

    hit: Optional[list[Hit]] = UNSET
    """A document that matches the search request."""


class HitsDict(TypedDict):
    found: NotRequired[int]
    start: NotRequired[int]
    cursor: NotRequired[str]
    hit: NotRequired[list[HitDict]]
