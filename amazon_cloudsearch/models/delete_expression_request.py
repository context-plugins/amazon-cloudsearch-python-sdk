from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteExpressionRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    expression_name: str = Field(alias="ExpressionName")
    """The name of the Expression to delete."""


class DeleteExpressionRequestDict(TypedDict):
    domain_name: str
    expression_name: str
