from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAnalysisSchemeRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    analysis_scheme_name: str = Field(alias="AnalysisSchemeName")
    """The name of the analysis scheme you want to delete."""


class DeleteAnalysisSchemeRequestDict(TypedDict):
    domain_name: str
    analysis_scheme_name: str
