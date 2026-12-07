from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDomainsRequest(SdkBaseModel):
    domain_names: Optional[list[str]] = Field(default=UNSET, alias="DomainNames")
    """The names of the domains you want to include in the response."""


class DescribeDomainsRequestDict(TypedDict):
    domain_names: NotRequired[list[str]]
