from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket_info import BucketInfo, BucketInfoDict
from .field_stats import FieldStats, FieldStatsDict
from .hits import Hits, HitsDict
from .search_status import SearchStatus, SearchStatusDict


class SearchResponse(SdkBaseModel):
    status: Optional[SearchStatus] = UNSET
    hits: Optional[Hits] = UNSET
    facets: Optional[dict[str, BucketInfo]] = UNSET
    """The requested facet information."""

    stats: Optional[dict[str, FieldStats]] = UNSET
    """The requested field statistics information."""


class SearchResponseDict(TypedDict):
    status: NotRequired[SearchStatusDict]
    hits: NotRequired[HitsDict]
    facets: NotRequired[dict[str, BucketInfoDict]]
    stats: NotRequired[dict[str, FieldStatsDict]]
