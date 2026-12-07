from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Hit(SdkBaseModel):
    id: Optional[str] = UNSET
    """The document ID of a document that matches the search request."""

    fields: Optional[dict[str, Any]] = UNSET
    """The fields returned from a document that matches the search request."""

    exprs: Optional[dict[str, str]] = UNSET
    """The expressions returned from a document that matches the search request."""

    highlights: Optional[dict[str, str]] = UNSET
    """The highlights returned from a document that matches the search request."""


class HitDict(TypedDict):
    id: NotRequired[str]
    fields: NotRequired[dict[str, Any]]
    exprs: NotRequired[dict[str, str]]
    highlights: NotRequired[dict[str, str]]
