from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_endpoint_options_status import DomainEndpointOptionsStatus, DomainEndpointOptionsStatusDict


class DescribeDomainEndpointOptionsResponse(SdkBaseModel):
    domain_endpoint_options: Optional[DomainEndpointOptionsStatus] = Field(default=UNSET, alias="DomainEndpointOptions")


class DescribeDomainEndpointOptionsResponseDict(TypedDict):
    domain_endpoint_options: NotRequired[DomainEndpointOptionsStatusDict]
