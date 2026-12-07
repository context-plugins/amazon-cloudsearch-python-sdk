from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeIndexFieldsRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    field_names: Optional[list[str]] = Field(default=UNSET, alias="FieldNames")
    """A list of the index fields you want to describe. If not specified, information is returned for all configured
    index fields."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class DescribeIndexFieldsRequestDict(TypedDict):
    domain_name: str
    field_names: NotRequired[list[str]]
    deployed: NotRequired[bool]
