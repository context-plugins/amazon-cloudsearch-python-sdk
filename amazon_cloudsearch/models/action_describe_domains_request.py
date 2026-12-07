from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeDomainsRequest(SdkBaseModel):
    action: Literal["DescribeDomains"] = Field(default="DescribeDomains", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_names: Optional[list[str]] = Field(default=UNSET, alias="DomainNames")
    """The names of the domains you want to include in the response."""


class ActionDescribeDomainsRequestDict(TypedDict):
    action: Literal["DescribeDomains"]
    version: Literal["2013-01-01"]
    domain_names: NotRequired[list[str]]
