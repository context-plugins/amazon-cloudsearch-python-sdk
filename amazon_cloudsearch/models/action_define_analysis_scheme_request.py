from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_scheme import AnalysisScheme, AnalysisSchemeDict


class ActionDefineAnalysisSchemeRequest(SdkBaseModel):
    action: Literal["DefineAnalysisScheme"] = Field(default="DefineAnalysisScheme", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    analysis_scheme: AnalysisScheme = Field(alias="AnalysisScheme")


class ActionDefineAnalysisSchemeRequestDict(TypedDict):
    action: Literal["DefineAnalysisScheme"]
    version: Literal["2013-01-01"]
    domain_name: str
    analysis_scheme: AnalysisSchemeDict
