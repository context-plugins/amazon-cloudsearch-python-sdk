from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_options import AnalysisOptions, AnalysisOptionsDict
from .enums.analysis_scheme_language import AnalysisSchemeLanguageOrStr


class AnalysisScheme(SdkBaseModel):
    analysis_scheme_name: str = Field(alias="AnalysisSchemeName")
    analysis_scheme_language: AnalysisSchemeLanguageOrStr = Field(alias="AnalysisSchemeLanguage")
    analysis_options: Optional[AnalysisOptions] = Field(default=UNSET, alias="AnalysisOptions")


class AnalysisSchemeDict(TypedDict):
    analysis_scheme_name: str
    analysis_scheme_language: AnalysisSchemeLanguageOrStr
    analysis_options: NotRequired[AnalysisOptionsDict]
