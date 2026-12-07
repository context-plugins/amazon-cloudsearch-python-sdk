from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Bucket(SdkBaseModel):
    value: Optional[str] = UNSET
    """The facet value being counted."""

    count: Optional[int] = UNSET
    """The number of hits that contain the facet value in the specified facet field."""


class BucketDict(TypedDict):
    value: NotRequired[str]
    count: NotRequired[int]
