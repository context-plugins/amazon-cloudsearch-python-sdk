from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSuggesterRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    suggester_name: str = Field(alias="SuggesterName")
    """Specifies the name of the suggester you want to delete."""


class DeleteSuggesterRequestDict(TypedDict):
    domain_name: str
    suggester_name: str
