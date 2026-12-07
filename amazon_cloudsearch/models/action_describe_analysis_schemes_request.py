from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeAnalysisSchemesRequest(SdkBaseModel):
    action: Literal["DescribeAnalysisSchemes"] = Field(default="DescribeAnalysisSchemes", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    analysis_scheme_names: Optional[list[str]] = Field(default=UNSET, alias="AnalysisSchemeNames")
    """The analysis schemes you want to describe."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class ActionDescribeAnalysisSchemesRequestDict(TypedDict):
    action: Literal["DescribeAnalysisSchemes"]
    version: Literal["2013-01-01"]
    domain_name: str
    analysis_scheme_names: NotRequired[list[str]]
    deployed: NotRequired[bool]
