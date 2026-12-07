from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionCreateDomainRequest(SdkBaseModel):
    action: Literal["CreateDomain"] = Field(default="CreateDomain", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """A name for the domain you are creating. Allowed characters are a-z (lower-case letters), 0-9, and hyphen (-).
    Domain names must start with a letter or number and be at least 3 and no more than 28 characters long."""


class ActionCreateDomainRequestDict(TypedDict):
    action: Literal["CreateDomain"]
    version: Literal["2013-01-01"]
    domain_name: str
