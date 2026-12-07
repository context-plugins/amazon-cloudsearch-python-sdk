from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDomainRequest(SdkBaseModel):
    action: Literal["DeleteDomain"] = Field(default="DeleteDomain", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to permanently delete."""


class ActionDeleteDomainRequestDict(TypedDict):
    action: Literal["DeleteDomain"]
    version: Literal["2013-01-01"]
    domain_name: str
