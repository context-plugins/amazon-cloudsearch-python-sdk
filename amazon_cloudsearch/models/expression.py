from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Expression(SdkBaseModel):
    expression_name: str = Field(alias="ExpressionName")
    expression_value: str = Field(alias="ExpressionValue")


class ExpressionDict(TypedDict):
    expression_name: str
    expression_value: str
