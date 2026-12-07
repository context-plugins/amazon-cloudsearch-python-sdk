from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suggest_model import SuggestModel, SuggestModelDict
from .suggest_status import SuggestStatus, SuggestStatusDict


class SuggestResponse(SdkBaseModel):
    status: Optional[SuggestStatus] = UNSET
    suggest: Optional[SuggestModel] = UNSET


class SuggestResponseDict(TypedDict):
    status: NotRequired[SuggestStatusDict]
    suggest: NotRequired[SuggestModelDict]
