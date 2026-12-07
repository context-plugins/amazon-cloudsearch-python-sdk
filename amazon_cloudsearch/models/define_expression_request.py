from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .expression import Expression, ExpressionDict


class DefineExpressionRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    expression: Expression = Field(alias="Expression")


class DefineExpressionRequestDict(TypedDict):
    domain_name: str
    expression: ExpressionDict
