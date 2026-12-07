from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUpdateAvailabilityOptionsRequest(SdkBaseModel):
    action: Literal["UpdateAvailabilityOptions"] = Field(default="UpdateAvailabilityOptions", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    multi_az: bool = Field(alias="MultiAZ")
    """You expand an existing search domain to a second Availability Zone by setting the Multi-AZ option to true.
    Similarly, you can turn off the Multi-AZ option to downgrade the domain to a single Availability Zone by setting the
    Multi-AZ option to false."""


class ActionUpdateAvailabilityOptionsRequestDict(TypedDict):
    action: Literal["UpdateAvailabilityOptions"]
    version: Literal["2013-01-01"]
    domain_name: str
    multi_az: bool
