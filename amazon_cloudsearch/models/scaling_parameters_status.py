from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict
from .scaling_parameters import ScalingParameters, ScalingParametersDict


class ScalingParametersStatus(SdkBaseModel):
    options: ScalingParameters = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class ScalingParametersStatusDict(TypedDict):
    options: ScalingParametersDict
    status: OptionStatusDict
