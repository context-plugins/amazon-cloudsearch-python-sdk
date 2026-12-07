from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteSuggesterRequest(SdkBaseModel):
    action: Literal["DeleteSuggester"] = Field(default="DeleteSuggester", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    suggester_name: str = Field(alias="SuggesterName")
    """Specifies the name of the suggester you want to delete."""


class ActionDeleteSuggesterRequestDict(TypedDict):
    action: Literal["DeleteSuggester"]
    version: Literal["2013-01-01"]
    domain_name: str
    suggester_name: str
