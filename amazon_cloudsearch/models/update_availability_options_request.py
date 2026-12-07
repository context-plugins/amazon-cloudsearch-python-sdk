from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateAvailabilityOptionsRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    multi_az: bool = Field(alias="MultiAZ")
    """You expand an existing search domain to a second Availability Zone by setting the Multi-AZ option to true.
    Similarly, you can turn off the Multi-AZ option to downgrade the domain to a single Availability Zone by setting the
    Multi-AZ option to false."""


class UpdateAvailabilityOptionsRequestDict(TypedDict):
    domain_name: str
    multi_az: bool
