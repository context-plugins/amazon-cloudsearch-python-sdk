from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_scheme_status import AnalysisSchemeStatus, AnalysisSchemeStatusDict


class DefineAnalysisSchemeResponse(SdkBaseModel):
    analysis_scheme: AnalysisSchemeStatus = Field(alias="AnalysisScheme")


class DefineAnalysisSchemeResponseDict(TypedDict):
    analysis_scheme: AnalysisSchemeStatusDict
