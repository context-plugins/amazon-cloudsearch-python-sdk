from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuggestionMatch(SdkBaseModel):
    suggestion: Optional[str] = UNSET
    """The string that matches the query string specified in the SuggestRequest."""

    score: Optional[int] = UNSET
    """The relevance score of a suggested match."""

    id: Optional[str] = UNSET
    """The document ID of the suggested document."""


class SuggestionMatchDict(TypedDict):
    suggestion: NotRequired[str]
    score: NotRequired[int]
    id: NotRequired[str]
