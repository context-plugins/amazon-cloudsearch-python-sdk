from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_options_status import AvailabilityOptionsStatus, AvailabilityOptionsStatusDict


class DescribeAvailabilityOptionsResponse(SdkBaseModel):
    availability_options: Optional[AvailabilityOptionsStatus] = Field(default=UNSET, alias="AvailabilityOptions")


class DescribeAvailabilityOptionsResponseDict(TypedDict):
    availability_options: NotRequired[AvailabilityOptionsStatusDict]
