from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict
from .suggester import Suggester, SuggesterDict


class SuggesterStatus(SdkBaseModel):
    options: Suggester = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class SuggesterStatusDict(TypedDict):
    options: SuggesterDict
    status: OptionStatusDict
