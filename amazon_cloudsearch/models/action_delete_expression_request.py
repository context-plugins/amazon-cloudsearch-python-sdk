from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteExpressionRequest(SdkBaseModel):
    action: Literal["DeleteExpression"] = Field(default="DeleteExpression", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    expression_name: str = Field(alias="ExpressionName")
    """The name of the Expression to delete."""


class ActionDeleteExpressionRequestDict(TypedDict):
    action: Literal["DeleteExpression"]
    version: Literal["2013-01-01"]
    domain_name: str
    expression_name: str
