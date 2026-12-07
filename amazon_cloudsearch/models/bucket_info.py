from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket import Bucket, BucketDict


class BucketInfo(SdkBaseModel):
    buckets: Optional[list[Bucket]] = UNSET
    """A list of the calculated facet values and counts."""


class BucketInfoDict(TypedDict):
    buckets: NotRequired[list[BucketDict]]
