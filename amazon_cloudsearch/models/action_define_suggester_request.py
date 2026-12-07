from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .suggester import Suggester, SuggesterDict


class ActionDefineSuggesterRequest(SdkBaseModel):
    action: Literal["DefineSuggester"] = Field(default="DefineSuggester", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    suggester: Suggester = Field(alias="Suggester")


class ActionDefineSuggesterRequestDict(TypedDict):
    action: Literal["DefineSuggester"]
    version: Literal["2013-01-01"]
    domain_name: str
    suggester: SuggesterDict
