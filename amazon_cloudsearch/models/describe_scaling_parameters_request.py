from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeScalingParametersRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")


class DescribeScalingParametersRequestDict(TypedDict):
    domain_name: str
