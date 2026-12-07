from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeServiceAccessPoliciesRequest(SdkBaseModel):
    action: Literal["DescribeServiceAccessPolicies"] = Field(default="DescribeServiceAccessPolicies", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class ActionDescribeServiceAccessPoliciesRequestDict(TypedDict):
    action: Literal["DescribeServiceAccessPolicies"]
    version: Literal["2013-01-01"]
    domain_name: str
    deployed: NotRequired[bool]
