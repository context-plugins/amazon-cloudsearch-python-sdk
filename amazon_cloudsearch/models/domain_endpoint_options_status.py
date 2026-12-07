from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_endpoint_options import DomainEndpointOptions, DomainEndpointOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class DomainEndpointOptionsStatus(SdkBaseModel):
    options: DomainEndpointOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class DomainEndpointOptionsStatusDict(TypedDict):
    options: DomainEndpointOptionsDict
    status: OptionStatusDict
