from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeIndexFieldsRequest(SdkBaseModel):
    action: Literal["DescribeIndexFields"] = Field(default="DescribeIndexFields", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    field_names: Optional[list[str]] = Field(default=UNSET, alias="FieldNames")
    """A list of the index fields you want to describe. If not specified, information is returned for all configured
    index fields."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class ActionDescribeIndexFieldsRequestDict(TypedDict):
    action: Literal["DescribeIndexFields"]
    version: Literal["2013-01-01"]
    domain_name: str
    field_names: NotRequired[list[str]]
    deployed: NotRequired[bool]
