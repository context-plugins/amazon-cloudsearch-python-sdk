from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_scheme_status import AnalysisSchemeStatus, AnalysisSchemeStatusDict


class DescribeAnalysisSchemesResponse(SdkBaseModel):
    analysis_schemes: list[AnalysisSchemeStatus] = Field(alias="AnalysisSchemes")
    """The analysis scheme descriptions."""


class DescribeAnalysisSchemesResponseDict(TypedDict):
    analysis_schemes: list[AnalysisSchemeStatusDict]
