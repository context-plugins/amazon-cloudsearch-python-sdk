from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scaling_parameters_status import ScalingParametersStatus, ScalingParametersStatusDict


class DescribeScalingParametersResponse(SdkBaseModel):
    scaling_parameters: ScalingParametersStatus = Field(alias="ScalingParameters")


class DescribeScalingParametersResponseDict(TypedDict):
    scaling_parameters: ScalingParametersStatusDict
