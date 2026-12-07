from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .suggester_status import SuggesterStatus, SuggesterStatusDict


class DeleteSuggesterResponse(SdkBaseModel):
    suggester: SuggesterStatus = Field(alias="Suggester")


class DeleteSuggesterResponseDict(TypedDict):
    suggester: SuggesterStatusDict
