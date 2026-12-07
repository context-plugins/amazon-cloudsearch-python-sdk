from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_endpoint_options import DomainEndpointOptions, DomainEndpointOptionsDict


class ActionUpdateDomainEndpointOptionsRequest(SdkBaseModel):
    action: Literal["UpdateDomainEndpointOptions"] = Field(default="UpdateDomainEndpointOptions", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """A string that represents the name of a domain."""

    domain_endpoint_options: DomainEndpointOptions = Field(alias="DomainEndpointOptions")


class ActionUpdateDomainEndpointOptionsRequestDict(TypedDict):
    action: Literal["UpdateDomainEndpointOptions"]
    version: Literal["2013-01-01"]
    domain_name: str
    domain_endpoint_options: DomainEndpointOptionsDict
