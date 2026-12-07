from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_scheme import AnalysisScheme, AnalysisSchemeDict
from .option_status import OptionStatus, OptionStatusDict


class AnalysisSchemeStatus(SdkBaseModel):
    options: AnalysisScheme = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class AnalysisSchemeStatusDict(TypedDict):
    options: AnalysisSchemeDict
    status: OptionStatusDict
