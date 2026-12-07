from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeExpressionsRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    expression_names: Optional[list[str]] = Field(default=UNSET, alias="ExpressionNames")
    """Limits the DescribeExpressions response to the specified expressions. If not specified, all expressions are
    shown."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class DescribeExpressionsRequestDict(TypedDict):
    domain_name: str
    expression_names: NotRequired[list[str]]
    deployed: NotRequired[bool]
