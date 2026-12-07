from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_policies_status import AccessPoliciesStatus, AccessPoliciesStatusDict


class UpdateServiceAccessPoliciesResponse(SdkBaseModel):
    access_policies: AccessPoliciesStatus = Field(alias="AccessPolicies")


class UpdateServiceAccessPoliciesResponseDict(TypedDict):
    access_policies: AccessPoliciesStatusDict
