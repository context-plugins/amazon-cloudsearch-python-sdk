from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_scheme_status import AnalysisSchemeStatus, AnalysisSchemeStatusDict


class DeleteAnalysisSchemeResponse(SdkBaseModel):
    analysis_scheme: AnalysisSchemeStatus = Field(alias="AnalysisScheme")


class DeleteAnalysisSchemeResponseDict(TypedDict):
    analysis_scheme: AnalysisSchemeStatusDict
