from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeExpressionsRequest(SdkBaseModel):
    action: Literal["DescribeExpressions"] = Field(default="DescribeExpressions", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    expression_names: Optional[list[str]] = Field(default=UNSET, alias="ExpressionNames")
    """Limits the DescribeExpressions response to the specified expressions. If not specified, all expressions are
    shown."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class ActionDescribeExpressionsRequestDict(TypedDict):
    action: Literal["DescribeExpressions"]
    version: Literal["2013-01-01"]
    domain_name: str
    expression_names: NotRequired[list[str]]
    deployed: NotRequired[bool]
