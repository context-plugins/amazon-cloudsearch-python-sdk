from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .expression import Expression, ExpressionDict
from .option_status import OptionStatus, OptionStatusDict


class ExpressionStatus(SdkBaseModel):
    options: Expression = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class ExpressionStatusDict(TypedDict):
    options: ExpressionDict
    status: OptionStatusDict
