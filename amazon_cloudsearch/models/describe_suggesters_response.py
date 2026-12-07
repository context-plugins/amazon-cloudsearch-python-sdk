from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .suggester_status import SuggesterStatus, SuggesterStatusDict


class DescribeSuggestersResponse(SdkBaseModel):
    suggesters: list[SuggesterStatus] = Field(alias="Suggesters")
    """The suggesters configured for the domain specified in the request."""


class DescribeSuggestersResponseDict(TypedDict):
    suggesters: list[SuggesterStatusDict]
