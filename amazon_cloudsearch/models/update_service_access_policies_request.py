from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateServiceAccessPoliciesRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    access_policies: str = Field(alias="AccessPolicies")
    """The access rules you want to configure. These rules replace any existing rules."""


class UpdateServiceAccessPoliciesRequestDict(TypedDict):
    domain_name: str
    access_policies: str
