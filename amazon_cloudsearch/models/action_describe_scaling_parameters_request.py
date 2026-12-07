from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeScalingParametersRequest(SdkBaseModel):
    action: Literal["DescribeScalingParameters"] = Field(default="DescribeScalingParameters", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")


class ActionDescribeScalingParametersRequestDict(TypedDict):
    action: Literal["DescribeScalingParameters"]
    version: Literal["2013-01-01"]
    domain_name: str
