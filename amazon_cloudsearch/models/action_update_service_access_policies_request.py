from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUpdateServiceAccessPoliciesRequest(SdkBaseModel):
    action: Literal["UpdateServiceAccessPolicies"] = Field(default="UpdateServiceAccessPolicies", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    access_policies: str = Field(alias="AccessPolicies")
    """The access rules you want to configure. These rules replace any existing rules."""


class ActionUpdateServiceAccessPoliciesRequestDict(TypedDict):
    action: Literal["UpdateServiceAccessPolicies"]
    version: Literal["2013-01-01"]
    domain_name: str
    access_policies: str
