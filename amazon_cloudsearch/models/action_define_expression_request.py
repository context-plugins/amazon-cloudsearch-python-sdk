from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .expression import Expression, ExpressionDict


class ActionDefineExpressionRequest(SdkBaseModel):
    action: Literal["DefineExpression"] = Field(default="DefineExpression", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    expression: Expression = Field(alias="Expression")


class ActionDefineExpressionRequestDict(TypedDict):
    action: Literal["DefineExpression"]
    version: Literal["2013-01-01"]
    domain_name: str
    expression: ExpressionDict
