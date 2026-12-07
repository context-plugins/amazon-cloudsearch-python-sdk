from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .suggester import Suggester, SuggesterDict


class DefineSuggesterRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    suggester: Suggester = Field(alias="Suggester")


class DefineSuggesterRequestDict(TypedDict):
    domain_name: str
    suggester: SuggesterDict
