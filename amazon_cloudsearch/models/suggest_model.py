from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suggestion_match import SuggestionMatch, SuggestionMatchDict


class SuggestModel(SdkBaseModel):
    query: Optional[str] = UNSET
    """The query string specified in the suggest request."""

    found: Optional[int] = UNSET
    """The number of documents that were found to match the query string."""

    suggestions: Optional[list[SuggestionMatch]] = UNSET
    """The documents that match the query string."""


class SuggestModelDict(TypedDict):
    query: NotRequired[str]
    found: NotRequired[int]
    suggestions: NotRequired[list[SuggestionMatchDict]]
