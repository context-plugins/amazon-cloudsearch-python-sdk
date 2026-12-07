from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .expression_status import ExpressionStatus, ExpressionStatusDict


class DeleteExpressionResponse(SdkBaseModel):
    expression: ExpressionStatus = Field(alias="Expression")


class DeleteExpressionResponseDict(TypedDict):
    expression: ExpressionStatusDict
