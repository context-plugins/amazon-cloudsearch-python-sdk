from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_policies_status import AccessPoliciesStatus, AccessPoliciesStatusDict


class DescribeServiceAccessPoliciesResponse(SdkBaseModel):
    access_policies: AccessPoliciesStatus = Field(alias="AccessPolicies")


class DescribeServiceAccessPoliciesResponseDict(TypedDict):
    access_policies: AccessPoliciesStatusDict
