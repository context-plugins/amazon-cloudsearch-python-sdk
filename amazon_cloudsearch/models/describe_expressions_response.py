from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .expression_status import ExpressionStatus, ExpressionStatusDict


class DescribeExpressionsResponse(SdkBaseModel):
    expressions: list[ExpressionStatus] = Field(alias="Expressions")
    """The expressions configured for the domain."""


class DescribeExpressionsResponseDict(TypedDict):
    expressions: list[ExpressionStatusDict]
