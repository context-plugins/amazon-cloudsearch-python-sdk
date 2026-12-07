from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scaling_parameters import ScalingParameters, ScalingParametersDict


class ActionUpdateScalingParametersRequest(SdkBaseModel):
    action: Literal["UpdateScalingParameters"] = Field(default="UpdateScalingParameters", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    scaling_parameters: ScalingParameters = Field(alias="ScalingParameters")


class ActionUpdateScalingParametersRequestDict(TypedDict):
    action: Literal["UpdateScalingParameters"]
    version: Literal["2013-01-01"]
    domain_name: str
    scaling_parameters: ScalingParametersDict
