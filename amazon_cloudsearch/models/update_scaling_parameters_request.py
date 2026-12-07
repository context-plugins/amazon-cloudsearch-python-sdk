from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scaling_parameters import ScalingParameters, ScalingParametersDict


class UpdateScalingParametersRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    scaling_parameters: ScalingParameters = Field(alias="ScalingParameters")


class UpdateScalingParametersRequestDict(TypedDict):
    domain_name: str
    scaling_parameters: ScalingParametersDict
