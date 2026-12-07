from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_endpoint_options import DomainEndpointOptions, DomainEndpointOptionsDict


class UpdateDomainEndpointOptionsRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """A string that represents the name of a domain."""

    domain_endpoint_options: DomainEndpointOptions = Field(alias="DomainEndpointOptions")


class UpdateDomainEndpointOptionsRequestDict(TypedDict):
    domain_name: str
    domain_endpoint_options: DomainEndpointOptionsDict
