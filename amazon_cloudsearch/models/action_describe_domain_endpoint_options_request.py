from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeDomainEndpointOptionsRequest(SdkBaseModel):
    action: Literal["DescribeDomainEndpointOptions"] = Field(default="DescribeDomainEndpointOptions", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """A string that represents the name of a domain."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to retrieve the latest configuration (which might be in a Processing state) or the current, active
    configuration. Defaults to false."""


class ActionDescribeDomainEndpointOptionsRequestDict(TypedDict):
    action: Literal["DescribeDomainEndpointOptions"]
    version: Literal["2013-01-01"]
    domain_name: str
    deployed: NotRequired[bool]
