from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDomainEndpointOptionsRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """A string that represents the name of a domain."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to retrieve the latest configuration (which might be in a Processing state) or the current, active
    configuration. Defaults to false."""


class DescribeDomainEndpointOptionsRequestDict(TypedDict):
    domain_name: str
    deployed: NotRequired[bool]
