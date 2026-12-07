from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BuildSuggestersRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")


class BuildSuggestersRequestDict(TypedDict):
    domain_name: str
