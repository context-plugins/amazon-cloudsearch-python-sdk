from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict


class AvailabilityOptionsStatus(SdkBaseModel):
    options: bool = Field(alias="Options")
    """The availability options configured for the domain."""

    status: OptionStatus = Field(alias="Status")


class AvailabilityOptionsStatusDict(TypedDict):
    options: bool
    status: OptionStatusDict
