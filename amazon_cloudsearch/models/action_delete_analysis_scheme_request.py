from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteAnalysisSchemeRequest(SdkBaseModel):
    action: Literal["DeleteAnalysisScheme"] = Field(default="DeleteAnalysisScheme", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    analysis_scheme_name: str = Field(alias="AnalysisSchemeName")
    """The name of the analysis scheme you want to delete."""


class ActionDeleteAnalysisSchemeRequestDict(TypedDict):
    action: Literal["DeleteAnalysisScheme"]
    version: Literal["2013-01-01"]
    domain_name: str
    analysis_scheme_name: str
