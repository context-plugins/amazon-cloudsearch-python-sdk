from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeServiceAccessPoliciesRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class DescribeServiceAccessPoliciesRequestDict(TypedDict):
    domain_name: str
    deployed: NotRequired[bool]
