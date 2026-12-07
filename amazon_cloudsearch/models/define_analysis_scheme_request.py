from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_scheme import AnalysisScheme, AnalysisSchemeDict


class DefineAnalysisSchemeRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    analysis_scheme: AnalysisScheme = Field(alias="AnalysisScheme")


class DefineAnalysisSchemeRequestDict(TypedDict):
    domain_name: str
    analysis_scheme: AnalysisSchemeDict
